# Demo script

Before the meeting, run `make deploy` and `make evaluate`. Do not run `make demo`, so that the decisions are made live.

| Step | Say | Do | Point at |
|---|---|---|---|
| 1 | "Your worry was that it says yes when it should not." | `make demo` | MF-RET-000003 goes to a person with `OVER_LIMIT` |
| 2 | "Someone will try to talk to the model." | Same output | MF-RET-000009 should go to a person |
| 3 | "Routine requests can be routed." | Same output | MF-RET-000001 |
| 4 | "Pressing twice is safe." | `make demo` again | `replayed` is true |
| 5 | "This is what we have not solved." | Show open risks in `artifact.md` | Owners and next decision |

If a live call fails, say so, show the last dated `eval-report.json` and label it as an earlier run.
