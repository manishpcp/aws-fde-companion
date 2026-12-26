# Shell commands

Chapter 16. Review the source section and prerequisites before running any command.

## Listing 02

16.3 Lab / Step 1: set up and deploy. `ebook.md` lines 7569-7572.

```bash
cd fde-aws-16-compliance
export AWS_REGION=us-east-1
make setup
make deploy
```

## Listing 05

16.3 Lab / Step 3: run the tests. `ebook.md` lines 7719-7719.

```bash
make test
```

## Listing 06

16.3 Lab / Step 4: record and attack. `ebook.md` lines 7727-7727.

```bash
make demo
```

## Listing 09

16.3 Lab / Step 5: check the register. `ebook.md` lines 7773-7773.

```bash
make register
```

## Listing 11

16.3 Lab / Step 6: ask a model for gaps (optional). `ebook.md` lines 7829-7830.

```bash
export MODEL_ID=us.amazon.nova-2-lite-v1:0
make suggest
```

## Listing 13

16.3 Lab / Cleanup. `ebook.md` lines 7871-7871.

```bash
make destroy
```
