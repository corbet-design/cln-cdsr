"""What `cds check .` does not yet refuse here. Each rule goes into cds, then out of here."""
import pathlib
import sys
import tomllib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def check_review(path, faults):
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return  # `cds check` reports it
    where = path.relative_to(ROOT)
    entry = data.get("entry")
    if isinstance(entry, str) and "examples" in entry.split("/")[1:]:
        faults.append(f"{where}: entry {entry!r} cannot use reserved sublevel name 'examples'")
    offers = [o for o in data.get("offer", []) if isinstance(o, dict)]
    for offer in offers:
        for key in ("media", "line"):
            if "\n" in str(offer.get(key, "")):
                faults.append(f"{where}: an offer's {key} must be a single line")
    labels = {o.get("label") for o in offers}
    for remark in data.get("remark", []):
        candidate = remark.get("candidate") if isinstance(remark, dict) else None
        # Empty and "all" are not labels; `cds check` says where they may stand.
        if labels and isinstance(candidate, str) and len(candidate) == 1 and candidate not in labels:
            faults.append(f"{where}: remark candidate {candidate!r} is not in [[offer]] labels")


def main():
    faults = [f"{n} is missing" for n in ("guide.md", "template.toml") if not (ROOT / n).is_file()]
    reviews = sorted((ROOT / "reviews").rglob("*.toml"))
    for path in reviews:
        check_review(path, faults)
    print("\n".join(faults) if faults else f"the rest holds: {len(reviews)} reviews")
    sys.exit(1 if faults else 0)


if __name__ == "__main__":
    main()
