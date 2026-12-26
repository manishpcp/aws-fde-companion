# Shell commands

Chapter 12. Review the source section and prerequisites before running any command.

## Listing 02

12.3 Lab / Step 1: Set up. `ebook.md` lines 5609-5610.

```bash
cp .env.example .env
make setup
```

## Listing 11

12.3 Lab / Step 5: Wire the graph. `ebook.md` lines 5761-5762.

```bash
make test APP=starter     # your work
make test                 # the solution
```

## Listing 13

12.3 Lab / Step 7: Deploy and run. `ebook.md` lines 5788-5789.

```bash
make deploy
make demo
```

## Listing 15

12.3 Lab / Step 8: Act as the approver. `ebook.md` lines 5823-5823.

```bash
make decide CLAIM=MF-CLM-000002 DECISION=approved BY=sam.thomas REASON="Checked"
```

## Listing 16

12.3 Lab / Step 8: Act as the approver. `ebook.md` lines 5829-5832.

```bash
make decide CLAIM=MF-CLM-000002 DECISION=approved BY=anita.rao REASON="Count confirmed"
make decide CLAIM=MF-CLM-000004 DECISION=rejected BY=anita.rao REASON="Filed late"
make decide CLAIM=MF-CLM-000006 DECISION=rejected BY=anita.rao REASON="Repeat claim"
make queue
```

## Listing 17

12.3 Lab / Cleanup. `ebook.md` lines 5851-5851.

```bash
make destroy
```
