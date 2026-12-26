# Shell commands

Chapter 9. Review the source section and prerequisites before running any command.

## Listing 02

9.3 Lab: build a bounded claims agent / Step 1: set up. `ebook.md` lines 4123-4125.

```bash
cp .env.example .env
make setup
make test
```

## Listing 05

9.3 Lab: build a bounded claims agent / Step 3: deploy. `ebook.md` lines 4160-4160.

```bash
make deploy
```

## Listing 09

9.3 Lab: build a bounded claims agent / Step 6: run the five claims. `ebook.md` lines 4276-4277.

```bash
make demo CODE=starter
make demo
```

## Listing 11

9.3 Lab: build a bounded claims agent / Expected result. `ebook.md` lines 4306-4308.

```bash
aws dynamodb get-item --table-name meridian-dev-ch09-claims \
  --key '{"pk":{"S":"DECISION#agent-MF-CLM-000004"}}' \
  --region us-east-1
```

## Listing 12

9.3 Lab: build a bounded claims agent / Cleanup. `ebook.md` lines 4333-4333.

```bash
make destroy
```
