# How to review candidates at the gate

`cdsr` is the gate between experiment (`cdse`) and production (`cds*`), and nothing else (`cds/docs/LOOP.md`). Judgments on finished works in production belong in `cdsq/findings/`, never here. Store each gate review at `reviews/<category>/<entry path>/<date>-<name>.toml`.

## Showing candidates blind (offer and pick)

Every candidate must pass `cdsq/checks/description.toml` before showing, with `made.toml` hidden (models, writers, request IDs). Run any model critic in a fresh session with no cross-session memory, no builder opinion, and author/model tags stripped from files (`grades/3-blind/KEY.md`, CC BY 4.0; `one-shot/dot-claude/agents/critic.md`, MIT). Model critics list concrete technical faults (with frame or second) and what works so fixes do not break it, **never** an overall grade — model totals drifted above the owner's and reversed his ranking ([most-satisfying-animation](https://github.com/Imaginative-Prompting/most-satisfying-animation), Imaginative Prompting, CC BY 4.0). Any model sort of candidates is a marked guess, never recorded as the person's word (`cds/docs/LOOP.md`).

Keep one offer easy to compare at a glance — up to `8` candidates as a starting point ([fleet](https://github.com/Imaginative-Prompting/fleet) `fleetd/briefs.py`, MIT). For an edit trial, show the current live entry alongside as a reference baseline (outside `[[offer]]`; keeping the live entry is `decision = "rest"`, `chosen = ""`). Any screen or chat uses the same **offer** and **pick** data:

- **Offer (`[[offer]]`):** `label` (candidate letter `"a"`, `"b"`, ... from `cdse/trials/<trial>/candidates/<letter>/`), `media` (picture or playable file path, or `""` for text), and `line` (one short line: `about`, identity or differing fields, or `[[part]]` diffs — never a wall of defaults). Short `words.md` and `examples/` travel alongside when needed. Shuffle display or playback positions (`1`, `2`, `3`) when presenting, then map back to the candidate letter before writing `[[offer]]`, `chosen`, and `[[remark]]`.
- **Motion and timed media:** never pass motion on isolated stills or sparse contact sheets. Before showing, an agent inspects consecutive frames across key seconds (`480 px` wide per frame as a starting point: `most-satisfying-animation` `sandcastles/revisions/REVISION-2.md` CC BY 4.0, `sandcastles/code/tools/phone_sheet.py` MIT); for the person, play matched renderings side by side at phone size (`960×540` / `540×960` as a starting point, `REVISION-2.md` CC BY 4.0).
- **Pick:** the person answers one question — pick one (`graduate`), tweak or mix (`again`), or park (`rest`) — with `chosen` (the candidate letter when `decision = "graduate"`, and `""` for `again` or `rest`) and/or free-text `said` (referenced candidates go in `[[remark]].candidate`).

## Actionable remarks

Every `[[remark]]` (`candidate`, `said`, `field`, `note`) tells the next round what to keep or change without guessing. Name the **frame or second** on timed works (`f1520`, `10.0s`), what missed or held, and the direction:

| Craft | What is taken from it | Source |
|---|---|---|
| Design critique | Keep scope explicit, separate critique from gate approval, track follow-ups. | [NN/g: Design Critiques](https://www.nngroup.com/articles/design-critiques/) |
| Usability | Pinpoint element and gap, not the user; separate structure from detail. | [NN/g: Actionable Usability Findings](https://www.nngroup.com/articles/actionable-usability-findings/) |
| Music notes | Give **where**, **element**, **symptom**, **direction**; mark what works ("don't touch"). | [Waves: Mix Feedback](https://usewaves.com/guides/how-to-give-mix-feedback-engineers-can-use) |
| Film dailies | Anchor notes to a frame, time range, or spot; track items one by one. | [Frame.io: Leave Comments](https://help.frame.io/en/articles/9090684-getting-started-how-do-i-leave-comments), [Receiving Feedback](https://workflow.frame.io/guide/receiving-feedback) |
| Code review | Critique the description, not the writer; explain *why*; tag (`candidate`, `field`) as keys. | [Google Eng Practices](https://google.github.io/eng-practices/review/reviewer/comments.html), [Conventional Comments](https://conventionalcomments.org/) |

## Reading remarks and keeping words verbatim

Invented sample (keep `reviews/` for real gate decisions):

```toml
contract = 1
category = "voice"
entry = "ada"
trial = "voice/ada"
commit = "0123456789abcdef0123456789abcdef01234567"
chosen = "b"
decision = "graduate"
by = "person"
said = "b is warm without being sweet; a sounds hurried."
about = "Warm without being sweet."

[[offer]]
label = "a"
media = "cdse/trials/voice/ada/candidates/a/examples/take/sample.wav"
line = "Bright, fast-paced narrator."

[[offer]]
label = "b"
media = "cdse/trials/voice/ada/candidates/b/examples/take/sample.wav"
line = "Measured, warm narrator."

[[remark]]
candidate = "a"
said = "a sounds hurried"
field = "pace"
note = "0.0s-3.0s: hurried; slow delivery."
```

- **Verbatim words beside derived fields:** keep exact words in `said` beside `chosen`/`decision`/`about`, and in `[[remark]].said` beside `field` and `note`. Never write a summary inside `said`, and build and judge the next round against `said` rather than only derived `about`/`note`.
- **One thought:** read consecutive sentences or messages from the person as one thought; a second sentence often names the fix for the first.
- **Floors and swaps:** `"At least X"` is a floor, not a target — never offer weaker. `"Have one be X"` adds or swaps without dropping unmentioned items.
- **Direct live-entry edit** (`"a little slower"`): `trial = ""`, `chosen = ""`, `decision = "graduate"`, `by = "person"`, `commit` = `<category_repo>` before edit; `said` and `about` hold the exact sentence (no `[[offer]]`). Commit in `cdsr`, then edit `<category_repo>` in one commit naming the review.
- **Unclear or conflicting notes:** never guess; ask in one line (*which candidate and direction*, or *`again` vs `rest`*).

## What to do with `"a, but warmer"`

Never overwrite `candidates/a/` and never graduate `a` unedited:

1. Commit a review (`decision = "again"`, `chosen = ""`, `said` verbatim, `about = "Keep a, make it warmer."`, `[[remark]]` on `a`) in `cdsr`.
2. In `cdse/trials/<trial>/`, pass `said` and `[[remark]]`, and write candidate `c/` with `from = [{ entry = "<trial>/a", takes = "<what is kept>" }]` (e.g. `entry = "voice/ada/a"`) in `made.toml`.
3. Any edit invalidates earlier checks: re-check `cdsq/checks/description.toml` and every prior `said` and `[[remark]]` on the new version before showing it again.

## Recipes: `graduate`, `again`, `rest`

1. **`graduate`** (`decision = "graduate"`, `chosen = "<letter>"`): check (`cds check .` and `python3 -I tools/reviews_check.py`) and commit in `cdsr`; copy `candidates/<chosen>/` (`state = "agreed"`) to `<category_repo>/entries/<entry>/` (or `shared/<name>/`) in one commit naming the review; keep `brief.md`, `candidates/`, `made.toml`, `learned.md` in `cdse` for `cai`, update `learned.md` (line 1: contents; line 2: `Graduated: candidate <chosen> to <category>/<entry> (<category commit>).`), and commit in `cdse`.
2. **`again`** (`decision = "again"`, `chosen = ""`, `>= 1` `[[remark]]`): check and commit in `cdsr` (`<category_repo>` untouched); pass `said` and `[[remark]]` to `cdse`, write new candidates with `from` and `request`/`by` in `made.toml`, then (since edits invalidate earlier checks) re-verify `cdsq/checks/description.toml` and every prior `said` and `[[remark]]` on the new version before committing in `cdse`.
3. **`rest`** (`decision = "rest"`, `chosen = ""`): check and commit in `cdsr` (`<category_repo>` untouched); update `cdse` `learned.md` (line 1: contents; line 2: `Rests: <why it rests and what it could fit instead>.`) and commit in `cdse`.
