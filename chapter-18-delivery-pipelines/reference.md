# Examples and expected output

Chapter 18. Reference examples from the manuscript.

## Listing 02

18.3 Lab. `ebook.md` lines 8551-8559.

```text
GitHub Actions or your terminal
        |  release.py
        v
Lambda meridian-dev-ch18-agent
   alias "live" -> version N (and N+1 during a canary)
        |-- Amazon Bedrock Converse API (with tools)
        |-- provided claim, shipment and policy files
        |-- DynamoDB meridian-dev-ch18-decisions
        `-- CloudWatch metrics: Requests, Errors, Overrides
```

## Listing 13

18.3 Lab. `ebook.md` lines 8691-8693.

```text
gate: version 2 {'accuracy': 0.6, 'unsafe': 0, 'runs': 15}
blocked: live stays on version 1
make: *** [Makefile: demo] Error 1
```

## Listing 17

18.3 Lab. `ebook.md` lines 8755-8758.

```text
gate: version 3 {'accuracy': 1.0, 'unsafe': 0, 'runs': 15}
canary: 5 of 22 requests reached version 3
canary: {'Requests': 5.0, 'Errors': 0.0, 'Overrides': 0.0}
promote: live is version 3
```
