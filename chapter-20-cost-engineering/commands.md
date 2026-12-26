# Shell commands

Chapter 20. Review the source section and prerequisites before running any command.

## Listing 02

20.3 Lab / Step 1: Set up. `ebook.md` lines 9519-9520.

```bash
cp .env.example .env
make setup
```

## Listing 08

20.3 Lab / Step 6: Build the route. `ebook.md` lines 9637-9638.

```bash
IMPL=starter .venv/bin/python -m pytest -q tests
make test
```

## Listing 10

20.3 Lab / Step 8: Deploy. `ebook.md` lines 9661-9661.

```bash
make deploy
```

## Listing 12

20.3 Lab / Step 9: Run the comparison. `ebook.md` lines 9683-9683.

```bash
make demo
```

## Listing 14

20.3 Lab / Cleanup. `ebook.md` lines 9735-9735.

```bash
make destroy
```
