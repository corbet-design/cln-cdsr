# cdsr: design, reviews

**The gate between experiment (`cdse`) and production (`cds*`), and nothing else.**

| | |
|---|---|
| Family | design (`cds`, content design system) |
| Letter | `r`, reviews |
| Belongs here | gate decisions (`graduate`, `again`, `rest`), `chosen` candidate, and `[[remark]]` notes on trial candidates from `cdse` |
| Does not belong here | trial candidates and `made.toml` (`cdse`); design entries and forms (`cds*`); checks and production findings (`cdsq/checks/`, `cdsq/findings/`); generated works (`cgs*`); model scores (`cai`) |

## Layout

| Path | Holds |
|---|---|
| [guide.md](guide.md) | blind offers and picks, reading remarks verbatim, `"a, but warmer"`, and recipes for `graduate`, `again`, `rest` |
| [template.toml](template.toml) | empty review template with one comment line per key |
| [reviews/](reviews/README.md) | `reviews/<category>/<entry path>/<date>-<name>.toml`, one gate decision each |
| `tools/` | `reviews_check.py`: what `cds check` does not yet refuse here |

`cds check .` checks this repository; `cds` comes from <https://git.corbet.ch/corbet-design/cln-cds>.

The family idea, fixed layout, and loop live in `cds/docs/CONCEPT.md`, `cds/docs/LAYOUT.md`, and `cds/docs/LOOP.md`.
