# Examples and expected output

Chapter 22. Reference examples from the manuscript.

## Listing 08

22.3 Lab: build an ROI calculator / Expected result. `ebook.md` lines 10556-10570.

```text
| Scenario | Hours saved/month | Net INR/month | 36-month INR | Payback |
|---|---|---|---|---|
| worst | 80 | -190,000 | -9,320,000 | never |
| base | 424 | -10,800 | -2,461,800 | never |
| best | 769 | 282,650 | 8,367,750 | month 7 |

Top five sensitivities (36-month INR, others at base):
- realisable_share: -4,237,300 to -686,300
- minutes_today: -4,136,800 to -786,800
- extra_error_rate: -4,230,600 to -1,577,400
- build_cost_inr: -3,461,800 to -1,961,800
- cost_per_hour_inr: -3,172,000 to -1,751,600

Base break-even extra error rate: 0.80%
Unproven inputs: 12 of 13
```
