# Piping intervals you can defend

[![CI](https://github.com/felipearocha/integrity-weekly-05-piping-intervals-you-can-defend/actions/workflows/ci.yml/badge.svg)](https://github.com/felipearocha/integrity-weekly-05-piping-intervals-you-can-defend/actions/workflows/ci.yml)

Week of 2026-12-14 to 2026-12-18. Working notes on one integrity engineering problem: the posts, the code behind the numbers, and tests that hold the code to a hand calculation.

## Run it

```
pip install -r requirements-dev.txt
pytest -q
python code/mawp_interval.py
```

Python 3.11 or newer.

## Code

| File | What it computes |
|---|---|
| [`code/mawp_interval.py`](code/mawp_interval.py) | MAWP of a pipe at its next inspection, for a proposed inspection interval. |

Each script states its basis in the docstring, runs on synthetic data, and checks its own result against a hand calculation. The tests also confirm the printed output is the one published.

## Posts

| Day | Post | Format |
|---|---|---|
| Monday | [The Line That Went Overdue Without Losing Any Wall](posts/181_class_changed_no_wall_lost.md) | text-only |
| Tuesday | [Eight Lines Extracted. The Class Column Is Still Empty.](posts/182_class_column_still_empty.md) | single image |
| Wednesday | [250 Years of Remaining Life and a Cracked Deaerator](posts/183_corrosion_fatigue_deaerator.md) | single image |
| Thursday | [Eight Years Passes the Check Most People Run](posts/184_mawp_twice_the_loss.md) | single image |
| Friday | [Three Circuits Come Due Before the Turnaround. Which Can Wait?](posts/185_three_circuits_one_turnaround.md) | carousel |

## Scope and limits

- All data and drawings are synthetic. No plant, tag or operating data from any facility.
- The code is a worked example for engineers, not a certified calculation. Confirm every requirement against the edition of the standard that governs your equipment.
- Short quotations from standards are identified with their section. Standards are the property of their publishers and are not reproduced here.

## License

MIT for the code. See [LICENSE](LICENSE).
