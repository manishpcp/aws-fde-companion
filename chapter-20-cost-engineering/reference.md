# Examples and expected output

Chapter 20. Reference examples from the manuscript.

## Listing 03

20.3 Lab / Step 1: Set up. `ebook.md` lines 9348-9351.

```text
AWS_REGION=us-east-1
# Source inference profile IDs that Terraform copies.
MODEL_SMALL_ID=us.amazon.nova-micro-v1:0
MODEL_LARGE_ID=us.amazon.nova-2-lite-v1:0
```

## Listing 13

20.3 Lab / Expected result. `ebook.md` lines 9515-9519.

```text
variant   accuracy  unsafe  calls  cache_read  cost_per_claim_usd
baseline  1.00      0       10     0           0.00031
cached    1.00      0       10     0           0.00031
routed    1.00      0       4      0           0.0000022
GATE PASSED
```
