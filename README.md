# KeyReach

Find the best order for a single row of up to six keys, given a sequence you expect to type. KeyReach counts how often one symbol follows another and tries every layout to minimize total travel along the row.

## Try it

Run from the repository root using Python 3.12 or 3.13. Only the standard library is required.

```sh
python3 app.py < example.json
```

The [sample](example.json) starts with `abcdef` and types `afafafafbebebecdcd`. Repeated trips between `a` and `f` each cost five positions in the original layout. The fitted layout puts those two keys next to each other.

```json
{"layout": "afbecd", "travel": 17, "original_travel": 59}
```

That saves 42 key positions on this sequence. The score measures movement between successive symbols. It excludes movement to the first key and measures neither elapsed time nor typing comfort.

## Fit your own layout

Supply a JSON object with `keys` (a string of 1–6 distinct symbols in their starting order) and `sample` (1–50,000 symbols drawn from those keys). Pipe it to the same command or call `solve(data)` in [app.py](app.py).

For every adjacent pair, travel equals the absolute difference between the two key positions. Repeating the same key costs zero. Counting transitions once lets the solver score up to 720 permutations without rescanning the sample for each one. If several layouts tie, the first optimum in permutation order wins. An optimal starting layout therefore stays in place.

## Test the optimizer

```sh
python3 -m unittest discover -v
```

The suite checks tie handling, single-key inputs and the CLI. [Reference comparisons](test_quality.py) independently score all layouts for 40 seeded samples and exercise the 50,000-symbol limit. The CLI accepts one JSON request up to 64 KiB. Invalid input returns a JSON error on standard error and exit code 2.

---

## Architecture & Repository Map

```mermaid
flowchart TD
    root["KeyReach"]
    root --> n0["app.py: Application entrypoint"]
    root --> n1["example.json: Structured JSON data / confi"]
    root --> n2["test_app.py: Automated test module"]
    root --> n3["test_quality.py: Automated test module"]
    root --> tests["Tests & Verification"]
```

## Project Overview

| Attribute | Details |
| --- | --- |
| **Repository** | `KeyReach` |
| **Status** | Active repository |
| **Files (tracked scope)** | 6 |
| **Primary Languages** | Python (3) |
| **Tests** | Included |
| **CI / Workflows** | Not configured |
| **License** | Not specified |

## Repository Structure

| Path | Type | Files | Purpose |
| --- | --- | ---: | --- |
| `.gitignore` | File | 1 | Git ignore rules |
| `app.py` | File | 1 | Application entrypoint |
| `example.json` | File | 1 | Structured JSON data / config |
| `README.md` | File | 1 | Project documentation |
| `test_app.py` | File | 1 | Automated test module |
| `test_quality.py` | File | 1 | Automated test module |

## Quick Reference Commands

| Task | Command |
| --- | --- |
| **Run tests** | `python3 -m unittest discover -p 'test*.py'` |
