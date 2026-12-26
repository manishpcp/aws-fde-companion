# Shell commands

Chapter 1. Review the source section and prerequisites before running any command.

## Listing 03

1.3 Lab / Step 1: Set up. `ebook.md` lines 234-234.

```bash
make setup
```

## Listing 05

1.3 Lab / Step 4: Rate yourself. `ebook.md` lines 287-287.

```bash
cp docs/ratings-template.csv my-ratings.csv
```

## Listing 06

1.3 Lab / Step 5: Complete the code. `ebook.md` lines 311-311.

```bash
make test IMPL=starter
```

## Listing 10

1.3 Lab / Step 6: Compare with the solution. `ebook.md` lines 357-357.

```bash
make test
```

## Listing 11

1.3 Lab / Step 7: Run the example. `ebook.md` lines 365-365.

```bash
make demo
```

## Listing 12

1.3 Lab / Step 8: Generate your own plan. `ebook.md` lines 379-379.

```bash
make demo RATINGS=my-ratings.csv NAME="Your Name" START=2027-01-04
```

## Listing 14

1.3 Lab / Cleanup. `ebook.md` lines 424-424.

```bash
rm -rf .venv .pytest_cache out
```
