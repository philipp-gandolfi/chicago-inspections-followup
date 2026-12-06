# chicago-inspections-followup

[![tests](https://github.com/philipp-gandolfi/chicago-inspections-followup/actions/workflows/tests.yml/badge.svg)](https://github.com/philipp-gandolfi/chicago-inspections-followup/actions/workflows/tests.yml)

**In 2014 Chicago published a model to find food establishments with critical violations sooner. chicago-inspections-followup asks whether that still holds on today's data, with the measure, the comparisons and the pass mark written down before the first run.**

Independent open-source project. Not affiliated with or endorsed by the City of Chicago or its Department of Public Health. Data: City of Chicago, Food Inspections (data.cityofchicago.org).

Status: `alpha` · Apache 2.0 · Python 3.11–3.13 · standard library at runtime

## Try it in two minutes

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/philipp-gandolfi/chicago-inspections-followup?quickstart=1)

**No install:** open a codespace, wait until the terminal is ready (about two minutes), then run `food-recheck demo`. A codespace runs on the free monthly hours of your own GitHub account.

With pip:

```sh
git clone https://github.com/philipp-gandolfi/chicago-inspections-followup
cd chicago-inspections-followup
python3 -m venv .venv && . .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -e .
food-recheck demo
```

## What you will see

```text
MODEL data: invented inspections; the scores are invented, not the city's model.
informative scores: 300 inspections, 65 with a critical violation; in score order they would have been found +11.60 days earlier on average, 69% of them earlier.
uninformative scores: 300 inspections, 65 with a critical violation; in score order they would have been found -4.12 days earlier on average, 37% of them earlier.
```

## The problem

Improvements fade. A study of management practices found that about half of the practices adopted were dropped within nine years. A predictive model is a routine too: its inputs change, its data sources move, and its advantage can disappear without anyone noticing. The only way to know is to check again, with the test fixed in advance.

## What it does

- [PLAN.md](PLAN.md) is the pre-registration: question, data window, measure, comparisons against the actual order and against random scores, and the pass mark, dated before any current data is scored.
- `food-recheck reorder scored.csv` runs the reordering comparison: same days and daily capacity as in reality, inspections reassigned in score order, and the mean number of days earlier that critical violations would have been found.
- `food-recheck fetch --since ... --until ...` downloads inspections for a window from the city's portal.
- The demo runs the comparison on invented inspections with an informative and an uninformative score, to show the measure separates the two.

## Run the checks

```sh
pip install -e ".[test]" ruff==0.16.9 mypy==2.4.1
ruff check . && ruff format --check .
mypy
pytest -q
```

## Status: alpha

No result on real data yet: the plan comes first, the run second. Rebuilding the 2014 features may not be possible for all of them; the plan requires listing every one that cannot be rebuilt. The comparison shows timing, not whether outbreaks were prevented.

## How this was built

Requirements, decision rules and acceptance criteria by Philipp Gandolfi. Implemented with AI coding assistants (Claude, ChatGPT); the model that builds a change never reviews it. Acceptance is based on the tests in this repository.

The review fields this project reports (problem, change, what to check, cost, comparison, review date) follow [progress-test](https://github.com/philipp-gandolfi/progress-test).

## Releases and security

Every release carries the wheel, the source archive, an SBOM and signed build provenance. Verify a download with `gh attestation verify <file> --repo philipp-gandolfi/chicago-inspections-followup`. Report a security problem privately, see [SECURITY.md](SECURITY.md).

## License

Apache 2.0, see [LICENSE](LICENSE).
