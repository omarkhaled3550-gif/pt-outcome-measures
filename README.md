# PT Outcome Measures

Scoring code for standardized physical therapy outcome measures, so rehab and health apps don't have to rewrite (and get wrong) the same formulas.

Started by a physical therapy student. Built with help from Claude.

## Measures so far

| Measure | What it scores | Range | Notes |
|---|---|---|---|
| LEFS | Lower limb function | 0–80 (higher = better) | MCID 9 points |
| Oswestry (ODI) | Low back pain disability | 0–100% (higher = worse) | Handles 1 missing section |
| Timed Up and Go | Mobility / fall risk | seconds | 13.5 s cutoff for older adults |
| Berg Balance Scale | Balance / fall risk | 0–56 (higher = better) | Low / medium / high risk bands |

Each file lists its source paper.

## Example

```python
from pt_outcome_measures import score_lefs, score_tug

score_lefs([3] * 20)
# {'total': 60, 'max': 80, 'percent_function': 75.0, 'mcid': 9}

score_tug(15.2)
# {'seconds': 15.2, 'cutoff': 13.5, 'increased_fall_risk': True}
```

## Run the tests

```
pip install pytest
pytest
```

## Planned

- More measures: DASH scoring, NDI, 6-Minute Walk Test norms, KOOS
- MDC values alongside MCIDs
- Population-specific cutoffs

## Important

This is for learning and software development. It is not a medical device. Check the original papers before using any cutoff in clinical decisions. Questionnaire texts are not included because some are copyrighted.

## License

MIT
