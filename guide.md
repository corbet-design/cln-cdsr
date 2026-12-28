# How to review candidates at the gate

`cdsr` is the gate between experiment (`cdse`) and production (`cds*`), and nothing else (`cds/docs/LOOP.md`). Judgments on finished works in production belong in `cdsq/findings/`, never here. Store each gate review at `reviews/<category>/<entry path>/<date>-<name>.toml`.

## Showing candidates blind so choosing takes seconds

Before showing anything, every candidate must pass `cdsq/checks/description.toml`. Present candidates `a`, `b`, `c` side by side without `made.toml` (hide model names, writer names, and request IDs):

1. Show only a one-line `about`, differing or identity fields (and `[[part]]` diffs for `shape = "parts"` categories), short `words.md`, and any `examples/` (`note`, `shows`, `like`, files) — never a wall of defaults.
2. When text cannot be judged alone (voices, sounds, motion, looks), play or show matched renderings side by side in randomized playback order with writer/model/request labels hidden, and map the chosen playback slot back to its candidate letter (`a`, `b`, `c`) before writing the review.
3. Ask one question: pick one (`graduate`), tweak or mix (`again`), or park (`rest`).

## Actionable remarks

Every `[[remark]]` (`candidate`, `field`, `note`) tells the next round what to keep or change without guessing:

| Craft | What is taken from it | Source |
|---|---|---|
| Design critique | Keep scope explicit, distinguish iterative critique from end-of-process approval review, and record notes and follow-ups. | [NN/g: Design Critiques](https://www.nngroup.com/articles/design-critiques/) |
| Usability reports | Pinpoint the specific design element and gap instead of blaming the user; separate structural flaws from local detail; state what failed rather than rewriting everything. | [NN/g: Actionable Usability Findings](https://www.nngroup.com/articles/actionable-usability-findings/) |
| Music production notes | Give **where**, **element**, **symptom**, and **direction**; mark what works ("don't touch"). | [Waves: Mix Feedback](https://usewaves.com/guides/how-to-give-mix-feedback-engineers-can-use) |
| Film dailies | Anchor each note to an exact frame, time range (Point A to Point B), or visual spot, and track items one by one. | [Frame.io: Leave Comments](https://help.frame.io/en/articles/9090684-getting-started-how-do-i-leave-comments), [Receiving Feedback](https://workflow.frame.io/guide/receiving-feedback) |
| Code review | Critique the description, not the writer; explain *why*; carry machine-readable tags (`candidate`, `field`) as keys, not prefixes in `note`. | [Google Eng Practices](https://google.github.io/eng-practices/review/reviewer/comments.html), [Conventional Comments](https://conventionalcomments.org/) |

## Turning one sentence into a decision and remarks

Below is an invented sample (keep `reviews/` for real gate decisions):

```toml
contract = 1
category = "voice"
entry = "ada"
trial = "voice/ada"
commit = "0123456789abcdef0123456789abcdef01234567"
chosen = "b"
decision = "graduate"
by = "person"
about = "Warm without being sweet."

[[remark]]
candidate = "a"
field = "pace"
note = "Hurried."
```

- **Direct change to a live entry** (`"a little slower"`): no trial is opened (`trial = ""`, `chosen = ""`, `decision = "graduate"`, `by = "person"`), `commit` is the `<category_repo>` commit being amended, and `about` holds the person's exact sentence (`[[remark]]` is optional, or uses `candidate = ""`). Check and commit the review in `cdsr`, then apply the edit in `<category_repo>` in one commit naming the review.
- **Spoken trial judgment** (`"b is warm without being sweet; a sounds hurried"`): set `chosen = "b"`, `decision = "graduate"`, `about = "Warm without being sweet."`, and map `"hurried"` via `<category>/form.toml` to `[[remark]]` (`candidate = "a"`, `field = "pace"`, `note = "Hurried."`). Use `field = "whole"` only when it spans the whole candidate or fits no field yet.
- **Unmapped sentence** (`"something feels off"`): do not guess a field or decision. Ask back: (1) *which candidate (`a`, `b`, `c`) and which part or direction felt wrong*; (2) *whether to adjust and try `again`, or park (`rest`)*.

## What to do with `"a, but warmer"`

Never overwrite `candidates/a/` and never graduate `a` unedited:

1. Write a review with `decision = "again"`, `chosen = ""`, `about = "Keep a, make it warmer."`, and `[[remark]]` on `candidate = "a"` naming the target field (or `"whole"`) and direction (`note = "Keep a's structure; shift delivery/tone warmer."`), then check and commit it in `cdsr`.
2. In `cdse/trials/<trial>/`, write a new candidate (`c/`, or a follow-up trial) recording `from = [{ entry = "<trial>/a", takes = "<what is kept>" }]` (for example `entry = "voice/ada/a"`) in `made.toml`.
3. Pass `cdsq/checks/description.toml` before showing the new candidate blindly for the next gate review.

## Exact recipes: `graduate`, `again`, `rest`

1. **`graduate`** (`decision = "graduate"`, `chosen = "<letter>"` for a trial):
   - Check the review with `python3 -I .ci/reviews_check.py` and commit it in `cdsr`.
   - Copy `cdse/trials/<trial>/candidates/<chosen>/` (`entry.toml` with `state = "agreed"`, `words.md`, `examples/`, sublevels) into `<category_repo>/entries/<entry>/` (or `shared/<name>/`) in **one commit that names the review** (`reviews/<category>/<entry path>/<date>-<name>.toml`).
   - Keep `brief.md`, `candidates/`, `made.toml`, and `learned.md` in `cdse` so model evaluation can join `chosen` with `made.toml`. Update `learned.md` (line 1: what is in it; line 2: `Graduated: candidate <chosen> to <category>/<entry> (<category commit>).`) and commit in `cdse`.
2. **`again`** (`decision = "again"`, `chosen = ""`, at least one `[[remark]]`):
   - Check the review with `python3 -I .ci/reviews_check.py` and commit it in `cdsr`; leave `<category_repo>` untouched.
   - Pass the `[[remark]]` list back to `cdse/trials/<trial>/`, write new candidate(s) in `candidates/` with `from` and `request`/`by` in `made.toml`, verify `cdsq/checks/description.toml`, and commit in `cdse` before the next review.
3. **`rest`** (`decision = "rest"`, `chosen = ""`):
   - Check the review with `python3 -I .ci/reviews_check.py` and commit it in `cdsr`; leave `<category_repo>` untouched.
   - Keep the trial in `cdse` as stock. Update `learned.md` (line 1: what is in it; line 2: `Rests: <why it rests and what it could fit instead>.`) and commit in `cdse`.
