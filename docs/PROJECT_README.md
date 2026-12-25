# Project name

> One sentence: what question this answers, for whom, in which market.

![CI](../../actions/workflows/ci.yml/badge.svg)

**Answer:** the main result in one or two sentences, with its units and dates.

## Background
- **Where it started:** the course, project or internship, and when. Use real dates only. Don't change commit dates to match.
- **Whose work it is:** say if it was solo. If it was a team, give the size and name your own part plainly. Don't name teammates without asking them.
- **Original:** link the paper, report or slides with its date. Check course, team, client and data rules first. If it can't be shared, say it isn't included and why.

## Why it matters
Two or three sentences on the real-world decision this supports (dispatch, settlement, siting, investment).

## Quick start
```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]" -c requirements-lock.txt
pytest
```

## Data
Every external dataset is listed in [`DATA_SOURCES.md`](DATA_SOURCES.md) with its owner, license, units and time zone.

## Method
Numbered steps a reader could repeat, in plain words.

## Results
Key figures or charts, each with the command that reproduces it.

## Check against published numbers
Compare at least one result or input with a published figure (EIA, an ISO or its market monitor, EPA, a national lab). Give both numbers, the difference and the likely reason. Keep the check even when the numbers disagree. If nothing comparable exists, say so. Add a test for any figure quoted here.

## Assumptions and limits
Write down what a reader could get wrong, for example interval-ending vs interval-beginning timestamps, local time vs UTC, or nominal vs real dollars. Say what wasn't checked.

Built with Claude.

## License
MIT. See [`LICENSE`](LICENSE).
