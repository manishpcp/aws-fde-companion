# Shell commands

Chapter 12. Review the source section and prerequisites before running any command.

## Listing 02

12.3 Lab / Step 1: Set up. `ebook.md` lines 5504-5505.

```bash
cp .env.example .env
make setup
```

## Listing 11

12.3 Lab / Step 5: Wire the graph. `ebook.md` lines 5656-5657.

```bash
make test APP=starter     # your work
make test                 # the solution
```

## Listing 13

12.3 Lab / Step 7: Deploy and run. `ebook.md` lines 5683-5684.

```bash
make deploy
make demo
```

## Listing 15

12.3 Lab / Step 8: Act as the approver. `ebook.md` lines 5718-5718.

```bash
make decide CLAIM=MF-CLM-000002 DECISION=approved BY=sam.thomas REASON="Checked"
```

## Listing 16

12.3 Lab / Step 8: Act as the approver. `ebook.md` lines 5724-5727.

```bash
make decide CLAIM=MF-CLM-000002 DECISION=approved BY=anita.rao REASON="Count confirmed"
make decide CLAIM=MF-CLM-000004 DECISION=rejected BY=anita.rao REASON="Filed late"
make decide CLAIM=MF-CLM-000006 DECISION=rejected BY=anita.rao REASON="Repeat claim"
make queue
```

## Listing 17

12.3 Lab / Cleanup. `ebook.md` lines 5746-5746.

```bash
make destroy
```
