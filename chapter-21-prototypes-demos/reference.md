# Examples and expected output

Chapter 21. Reference examples from the manuscript.

## Listing 02

21.3 Lab / Architecture. `ebook.md` lines 9959-9964.

```text
Browser -> web server on 127.0.0.1:8021 (your laptop)
             |-- data/*.jsonl            synthetic claims and shipments
             |-- assume role meridian-dev-ch21-demo
             |-- Amazon Bedrock Converse reads the claim description
             |-- DynamoDB meridian-dev-ch21-decisions stores outcomes
             '-- .demo-cache.json        answers recorded at rehearsal
```

## Listing 04

21.3 Lab / Step 1: Set up. `ebook.md` lines 9993-9995.

```text
AWS_REGION=us-east-1
BEDROCK_MODEL_ID=us.amazon.nova-2-lite-v1:0
DEMO_MODE=live
```

## Listing 12

21.3 Lab / Step 5: Rehearse. `ebook.md` lines 10115-10119.

```text
MF-CLM-000001 approved     live model       ok
MF-CLM-000002 needs_human  live model       ok
MF-CLM-000003 approved     live model       ok
MF-CLM-000004 needs_human  live model       ok
MF-CLM-000005 approved     live model       ok
```
