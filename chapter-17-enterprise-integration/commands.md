# Shell commands

Chapter 17. Review the source section and prerequisites before running any command.

## Listing 02

17.3 Lab / Step 1: Set up. `ebook.md` lines 7963-7964.

```bash
cp .env.example .env
make setup
```

## Listing 06

17.3 Lab / Step 4: Make the consumer idempotent. `ebook.md` lines 8056-8057.

```bash
make test SRC=starter
make test
```

## Listing 10

17.3 Lab / Step 8: Deploy. `ebook.md` lines 8131-8131.

```bash
make deploy SRC=starter
```

## Listing 11

17.3 Lab / Step 9: Run the demonstration. `ebook.md` lines 8139-8139.

```bash
make demo
```

## Listing 13

17.3 Lab / Step 9: Run the demonstration. `ebook.md` lines 8175-8175.

```bash
make destroy
```
