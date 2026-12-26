# Shell commands

Chapter 6. Review the source section and prerequisites before running any command.

## Listing 02

6.3 Lab: build a claims extractor / Step 1: set up. `ebook.md` lines 2527-2528.

```bash
cp .env.example .env
make setup
```

## Listing 04

6.3 Lab: build a claims extractor / Step 2: deploy the policy. `ebook.md` lines 2542-2542.

```bash
make deploy
```

## Listing 08

6.3 Lab: build a claims extractor / Step 5: run the weak prompt. `ebook.md` lines 2636-2636.

```bash
make demo PROMPT=v1 SCHEMA=off
```

## Listing 11

6.3 Lab: build a claims extractor / Step 8: test and compare. `ebook.md` lines 2755-2756.

```bash
make test
make demo
```

## Listing 12

6.3 Lab: build a claims extractor / Step 8: test and compare. `ebook.md` lines 2764-2765.

```bash
make demo PROMPT=v1
make demo SCHEMA=off
```

## Listing 13

6.3 Lab: build a claims extractor / Step 9: observe caching. `ebook.md` lines 2773-2773.

```bash
make cache
```

## Listing 16

6.3 Lab: build a claims extractor / Cleanup. `ebook.md` lines 2817-2817.

```bash
make destroy
```
