# Shell commands

Chapter 23. Review the source section and prerequisites before running any command.

## Listing 02

23.3 Lab / Step 1: set up and test. `ebook.md` lines 10913-10915.

```bash
cp .env.example .env    # set AWS_REGION and BEDROCK_MODEL_ID
make setup
make test
```

## Listing 03

23.3 Lab / Step 1: set up and test. `ebook.md` lines 10921-10922.

```bash
aws bedrock list-inference-profiles --region us-east-1 \
  --query "inferenceProfileSummaries[].inferenceProfileId"
```

## Listing 04

23.3 Lab / Step 2: deploy. `ebook.md` lines 10932-10932.

```bash
make deploy
```

## Listing 08

23.3 Lab / Step 5: run the pause and resume drill. `ebook.md` lines 11003-11003.

```bash
make demo OPERATOR="Priya Nair"
```

## Listing 11

23.3 Lab / Step 7: inject a fault. `ebook.md` lines 11061-11061.

```bash
make inject
```

## Listing 13

23.3 Lab / Step 8: run a cold read. `ebook.md` lines 11081-11081.

```bash
make cold-read FILE=handover/runbooks/decision-errors.md
```

## Listing 18

23.3 Lab / Cleanup. `ebook.md` lines 11142-11142.

```bash
make destroy
```
