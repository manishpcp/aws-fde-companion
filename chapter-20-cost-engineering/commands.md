# Shell commands

Chapter 20. Review the source section and prerequisites before running any command.

## Listing 02

20.3 Lab / Step 1: Set up. `ebook.md` lines 9341-9342.

```bash
cp .env.example .env
make setup
```

## Listing 08

20.3 Lab / Step 6: Build the route. `ebook.md` lines 9459-9460.

```bash
IMPL=starter .venv/bin/python -m pytest -q tests
make test
```

## Listing 10

20.3 Lab / Step 8: Deploy. `ebook.md` lines 9483-9483.

```bash
make deploy
```

## Listing 12

20.3 Lab / Step 9: Run the comparison. `ebook.md` lines 9505-9505.

```bash
make demo
```

## Listing 14

20.3 Lab / Cleanup. `ebook.md` lines 9557-9557.

```bash
make destroy
```
