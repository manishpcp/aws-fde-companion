# Shell commands

Chapter 9. Review the source section and prerequisites before running any command.

## Listing 02

9.3 Lab: build a bounded claims agent / Step 1: set up. `ebook.md` lines 4218-4220.

```bash
cp .env.example .env
make setup
make test
```

## Listing 05

9.3 Lab: build a bounded claims agent / Step 3: deploy. `ebook.md` lines 4255-4255.

```bash
make deploy
```

## Listing 09

9.3 Lab: build a bounded claims agent / Step 6: run the five claims. `ebook.md` lines 4371-4372.

```bash
make demo CODE=starter
make demo
```

## Listing 11

9.3 Lab: build a bounded claims agent / Expected result. `ebook.md` lines 4401-4403.

```bash
aws dynamodb get-item --table-name meridian-dev-ch09-claims \
  --key '{"pk":{"S":"DECISION#agent-MF-CLM-000004"}}' \
  --region us-east-1
```

## Listing 12

9.3 Lab: build a bounded claims agent / Cleanup. `ebook.md` lines 4428-4428.

```bash
make destroy
```
