# Examples and expected output

Chapter 12. Reference examples from the manuscript.

## Listing 03

12.3 Lab / Step 1: Set up. `ebook.md` lines 5511-5512.

```text
AWS_REGION=us-east-1
MODEL_ID=us.amazon.nova-2-lite-v1:0
```

## Listing 14

12.3 Lab / Expected result. `ebook.md` lines 5694-5708.

```text
MF-CLM-000001  approved    triage > fraud_check > approval
    Passed POL-01 to POL-04 checks
MF-CLM-000002  needs_human triage > fraud_check > approval
    POL-04: above the agent approval limit
MF-CLM-000003  approved    triage > fraud_check > approval
    Passed POL-01 to POL-04 checks
MF-CLM-000004  needs_human triage > approval
    Recommend rejection. POL-01: filed more than 14 days after delivery
MF-CLM-000005  approved    triage > fraud_check > approval
    Passed POL-01 to POL-04 checks
MF-CLM-000006  needs_human triage > fraud_check > approval
    Fraud check: earlier claim MF-CLM-000001 on the same shipment
MF-CLM-000002  INR  60000  POL-04: above the agent approval limit
MF-CLM-000004  INR   8000  Recommend rejection. POL-01: filed more than 14 days after delivery
MF-CLM-000006  INR  12000  Fraud check: earlier claim MF-CLM-000001 on the same shipment
```

## Listing 18

12.4 Customer artifact / Meridian claims: workflow and approval matrix. `ebook.md` lines 5758-5764.

```text
Claim received
  -> Triage: dates, ownership, value, wording
       -> rule broken: queue, with "recommend rejection"
       -> rules pass: Fraud check: repeat claim, contradiction
            -> Approval gate
                 -> clean and up to INR 25,000: approved by agent
                 -> otherwise: queue for a named person
```
