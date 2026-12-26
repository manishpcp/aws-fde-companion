# Shell commands

Chapter 15. Review the source section and prerequisites before running any command.

## Listing 03

15.3 Lab / Step 1: Set up and run the offline tests. `ebook.md` lines 7068-7070.

```bash
cd fde-aws-15-evaluation
make setup
make test
```

## Listing 08

15.3 Lab / Step 4: Write the gate. `ebook.md` lines 7169-7169.

```bash
IMPL=starter make test
```

## Listing 10

15.3 Lab / Step 5: Deploy the custom evaluator. `ebook.md` lines 7194-7194.

```bash
make deploy
```

## Listing 14

15.3 Lab / Step 7: Create the baseline. `ebook.md` lines 7282-7282.

```bash
make baseline
```

## Listing 15

15.3 Lab / Step 8: Test the risky change. `ebook.md` lines 7292-7292.

```bash
make demo
```

## Listing 18

15.3 Lab / Cleanup. `ebook.md` lines 7336-7336.

```bash
make destroy
```
