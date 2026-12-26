# Shell commands

Chapter 15. Review the source section and prerequisites before running any command.

## Listing 03

15.3 Lab / Step 1: Set up and run the offline tests. `ebook.md` lines 6920-6922.

```bash
cd fde-aws-15-evaluation
make setup
make test
```

## Listing 08

15.3 Lab / Step 4: Write the gate. `ebook.md` lines 7021-7021.

```bash
IMPL=starter make test
```

## Listing 10

15.3 Lab / Step 5: Deploy the custom evaluator. `ebook.md` lines 7046-7046.

```bash
make deploy
```

## Listing 14

15.3 Lab / Step 7: Create the baseline. `ebook.md` lines 7134-7134.

```bash
make baseline
```

## Listing 15

15.3 Lab / Step 8: Test the risky change. `ebook.md` lines 7144-7144.

```bash
make demo
```

## Listing 18

15.3 Lab / Cleanup. `ebook.md` lines 7188-7188.

```bash
make destroy
```
