"""Checks gate review files under reviews/ against cds/docs/LAYOUT.md and LOOP.md."""
import datetime
import pathlib
import re
import sys
import tomllib

DEFAULT_ROOT = pathlib.Path(__file__).resolve().parent.parent
NAME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
CANDIDATE = re.compile(r"[a-z]")
FILENAME = re.compile(r"(\d{4}-\d{2}-\d{2})-([a-z0-9]+(?:-[a-z0-9]+)*)\.toml")
HASH = re.compile(r"[0-9a-f]{40}|[0-9a-f]{64}")

CATEGORIES = {
    "brand", "cad", "deck", "face", "graphic", "humour", "image", "journey",
    "keynote", "look", "motion", "outline", "page", "sound", "story", "tone",
    "ui", "voice",
}
DECISIONS = {"graduate", "again", "rest"}
BY = {"person"}
REVIEW_KEYS = {
    "contract", "category", "entry", "trial", "commit",
    "chosen", "decision", "by", "about", "remark",
}
REMARK_KEYS = {"candidate", "field", "note"}


def non_empty_str(data, key, where, faults):
    val = data.get(key)
    if not isinstance(val, str) or not val.strip():
        faults.append(f"{where}: {key} must be a non-empty string")
        return ""
    return val


def check_entry_path(entry, where, faults):
    segs = entry.split("/")
    if not all(NAME.fullmatch(s) for s in segs):
        faults.append(f"{where}: entry {entry!r} must be a '/'-separated path of plain names")
        return None
    if "examples" in segs[1:]:
        faults.append(f"{where}: entry {entry!r} cannot use reserved sublevel name 'examples'")
        return None
    return entry


def check_trial(trial, category, where, faults):
    segs = trial.split("/")
    if len(segs) != 2 or not all(NAME.fullmatch(s) for s in segs):
        faults.append(f"{where}: trial {trial!r} must be <category>/<name>")
        return
    if category and segs[0] != category:
        faults.append(f"{where}: trial category {segs[0]!r} does not match category {category!r}")


def check_remark(remark, idx, has_trial, where, faults):
    loc = f"{where} remark[{idx}]"
    if not isinstance(remark, dict):
        faults.append(f"{loc}: must be a table")
        return
    faults.extend(f"{loc}: unknown key {k}" for k in remark.keys() - REMARK_KEYS)
    cand = remark.get("candidate")
    if not isinstance(cand, str):
        faults.append(f"{loc}: candidate must be a string")
    elif cand == "":
        if has_trial:
            faults.append(f"{loc}: candidate cannot be empty when trial is set")
    elif cand != "all" and not CANDIDATE.fullmatch(cand):
        faults.append(f"{loc}: candidate {cand!r} must be a lowercase letter or 'all'")
    field = non_empty_str(remark, "field", loc, faults)
    if field and field != "whole" and not NAME.fullmatch(field):
        faults.append(f"{loc}: field {field!r} must be 'whole' or a plain name")
    non_empty_str(remark, "note", loc, faults)


def check_template(tpl, faults):
    try:
        data = tomllib.loads(tpl.read_text(encoding="utf-8"))
    except (OSError, ValueError) as err:
        faults.append(f"template.toml: {err}")
        return
    if type(data.get("contract")) is not int or data.get("contract") != 1:
        faults.append("template.toml: contract is not 1")
    faults.extend(f"template.toml: unknown key {k}" for k in data.keys() - REVIEW_KEYS)
    faults.extend(f"template.toml: missing key {k}" for k in sorted(REVIEW_KEYS - data.keys()))
    for k in REVIEW_KEYS - {"contract", "remark"}:
        if k in data and not isinstance(data[k], str):
            faults.append(f"template.toml: {k} must be a string")
    remarks = data.get("remark")
    if not isinstance(remarks, list) or len(remarks) != 1 or not isinstance(remarks[0], dict):
        faults.append("template.toml: must contain exactly one [[remark]] table")
        return
    r0 = remarks[0]
    faults.extend(f"template.toml remark[0]: unknown key {k}" for k in r0.keys() - REMARK_KEYS)
    faults.extend(f"template.toml remark[0]: missing key {k}" for k in sorted(REMARK_KEYS - r0.keys()))
    for k in REMARK_KEYS:
        if k in r0 and not isinstance(r0[k], str):
            faults.append(f"template.toml remark[0]: {k} must be a string")


def check_review(path, reviews_dir, faults):
    where = path.relative_to(reviews_dir.parent)
    if path.is_symlink():
        faults.append(f"{where}: symlinks are not allowed")
        return
    if path.suffix != ".toml":
        faults.append(f"{where}: review files must end in .toml")
        return

    rel = path.relative_to(reviews_dir)
    if len(rel.parts) < 3:
        faults.append(f"{where}: path must be reviews/<category>/<entry path>/<date>-<name>.toml")
        return

    m = FILENAME.fullmatch(path.name)
    if not m:
        faults.append(f"{where}: filename must be <YYYY-MM-DD>-<name>.toml")
    else:
        try:
            datetime.date.fromisoformat(m.group(1))
        except ValueError as err:
            faults.append(f"{where}: invalid date {m.group(1)!r}: {err}")

    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as err:
        faults.append(f"{where}: {err}")
        return

    if type(data.get("contract")) is not int or data.get("contract") != 1:
        faults.append(f"{where}: contract is not 1")
    faults.extend(f"{where}: unknown key {k}" for k in data.keys() - REVIEW_KEYS)

    category = non_empty_str(data, "category", where, faults)
    if category:
        if category not in CATEGORIES:
            faults.append(f"{where}: unknown category {category!r}")
        if rel.parts[0] != category:
            faults.append(f"{where}: path category {rel.parts[0]!r} does not match category {category!r}")

    entry = non_empty_str(data, "entry", where, faults)
    if entry:
        clean_entry = check_entry_path(entry, where, faults)
        path_entry = "/".join(rel.parts[1:-1])
        if clean_entry and path_entry != clean_entry:
            faults.append(f"{where}: path entry {path_entry!r} does not match entry {clean_entry!r}")

    trial = data.get("trial")
    if not isinstance(trial, str):
        faults.append(f"{where}: trial must be a string")
        trial = ""
    elif trial:
        check_trial(trial, category, where, faults)

    commit = non_empty_str(data, "commit", where, faults)
    if commit and not HASH.fullmatch(commit):
        faults.append(f"{where}: commit {commit!r} is not a full hash")

    chosen = data.get("chosen")
    if not isinstance(chosen, str):
        faults.append(f"{where}: chosen must be a string")
        chosen = ""
    elif chosen and not CANDIDATE.fullmatch(chosen):
        faults.append(f"{where}: chosen {chosen!r} must be empty or one lowercase letter")

    decision = non_empty_str(data, "decision", where, faults)
    if decision and decision not in DECISIONS:
        faults.append(f"{where}: unknown decision {decision!r}")

    if trial == "":
        if decision and decision != "graduate":
            faults.append(f"{where}: direct live-entry review (trial = \"\") requires decision = 'graduate'")
        if chosen:
            faults.append(f"{where}: chosen must be empty when trial is empty")
    else:
        if decision == "graduate" and not chosen:
            faults.append(f"{where}: decision 'graduate' on a trial requires a non-empty chosen candidate")
        if decision in ("again", "rest") and chosen:
            faults.append(f"{where}: chosen must be empty when decision is {decision!r}")

    by = non_empty_str(data, "by", where, faults)
    if by and by not in BY:
        faults.append(f"{where}: unknown by {by!r}")

    non_empty_str(data, "about", where, faults)

    remarks = data.get("remark", [])
    if not isinstance(remarks, list):
        faults.append(f"{where}: remark must be an array of tables")
        remarks = []
    for idx, remark in enumerate(remarks):
        check_remark(remark, idx, bool(trial), where, faults)

    if decision == "again" and not remarks:
        faults.append(f"{where}: decision 'again' must have at least one remark")


def check_root(root):
    faults = []
    for name in ("README.md", "guide.md", "template.toml"):
        if not (root / name).is_file():
            faults.append(f"{name} is missing")

    tpl = root / "template.toml"
    if tpl.is_file():
        check_template(tpl, faults)

    reviews_dir = root / "reviews"
    if not reviews_dir.is_dir():
        faults.append("reviews/ is missing")
        return faults, 0

    count = 0
    for path in sorted(reviews_dir.rglob("*")):
        if path.is_symlink():
            faults.append(f"{path.relative_to(root)}: symlinks are not allowed")
            continue
        if path.is_dir():
            continue
        if path == reviews_dir / "README.md":
            continue
        count += 1
        check_review(path, reviews_dir, faults)
    return faults, count


if __name__ == "__main__":
    target = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else DEFAULT_ROOT
    faults, count = check_root(target)
    print("\n".join(faults) if faults else f"reviews hold: {count} reviews")
    sys.exit(1 if faults else 0)
