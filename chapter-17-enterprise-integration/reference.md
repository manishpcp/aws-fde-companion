# Examples and expected output

Chapter 17. Reference examples from the manuscript.

## Listing 03

17.3 Lab / Step 2: Read the contract. `ebook.md` lines 7974-7975.

```text
CLAIM_NO|CONSIGNMENT|PARTY|TYP|AMT_PAISE|STS|FILED|REMARKS
MF-CLM-000001|MF-SHP-000001|MF-CUS-0001|DMG|1250000|R|05032026|Water damage to 5 fabric rolls
```

## Listing 12

17.3 Lab / Step 9: Run the demonstration. `ebook.md` lines 8149-8154.

```text
PROBE {"internet": "blocked"}
PASS  five claims stored
PASS  replay left five claims
PASS  bad row quarantined
Waiting for the conflicting claim to reach the DLQ (several minutes)
PASS  conflict sent to the dead-letter queue
```
