# Shell commands

Chapter 6. Review the source section and prerequisites before running any command.

## Listing 02

6.3 Lab: build a claims extractor / Step 1: set up. `ebook.md` lines 2587-2588.

```bash
cp .env.example .env
make setup
```

## Listing 04

6.3 Lab: build a claims extractor / Step 2: deploy the policy. `ebook.md` lines 2602-2602.

```bash
make deploy
```

## Listing 08

6.3 Lab: build a claims extractor / Step 5: run the weak prompt. `ebook.md` lines 2719-2719.

```bash
make demo PROMPT=v1 SCHEMA=off
```

## Listing 11

6.3 Lab: build a claims extractor / Step 8: test and compare. `ebook.md` lines 2838-2839.

```bash
make test
make demo
```

## Listing 12

6.3 Lab: build a claims extractor / Step 8: test and compare. `ebook.md` lines 2847-2848.

```bash
make demo PROMPT=v1
make demo SCHEMA=off
```

## Listing 13

6.3 Lab: build a claims extractor / Step 9: observe caching. `ebook.md` lines 2856-2856.

```bash
make cache
```

## Listing 16

6.3 Lab: build a claims extractor / Cleanup. `ebook.md` lines 2900-2900.

```bash
make destroy
```
