# Examples and expected output

Chapter 3. Reference examples from the manuscript.

## Listing 02

3.3 Lab / Architecture. `ebook.md` lines 1122-1123.

```text
data/usecases.jsonl + data/weights.json  ->  scorecard.py      ->  ranking and sensitivity
data/claims.jsonl + data/shipments.jsonl ->  profile_claims.py ->  reasons for human review
```

## Listing 12

3.3 Lab / Expected result. `ebook.md` lines 1297-1319.

```text
Ranking
  UC1  4.10  passes                            Claims triage and decision support
  UC2  3.80  passes                            Policy question assistant for handlers
  UC3  3.10  passes                            Customer claim status chatbot
  UC4  2.40  fails: owner, data_access         Shipment delay prediction
  UC5  2.20  fails: data_access                Claims fraud detection
Sensitivity (winner when one weight changes)
  value        x0.5: UC2
  value        x1.5: UC1
  data         x0.5: UC1
  data         x1.5: UC1
  feasibility  x0.5: UC1
  feasibility  x1.5: UC1
  safety       x0.5: UC1
  safety       x1.5: UC1
  adoption     x0.5: UC1
  adoption     x1.5: UC1
MF-CLM-000001  agent may approve
MF-CLM-000002  above agent limit
MF-CLM-000003  agent may approve
MF-CLM-000004  filed late
MF-CLM-000005  agent may approve
3 of 5 sample claims are within agent authority
```
