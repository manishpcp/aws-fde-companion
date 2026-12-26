# Shell commands

Chapter 8. Review the source section and prerequisites before running any command.

## Listing 02

8.3 Lab / Steps / Step 1: Prepare the repository. `ebook.md` lines 3677-3681.

```bash
cp .env.example .env
python3 -m venv .venv
source .venv/bin/activate
make setup
aws sts get-caller-identity
```

## Listing 07

8.3 Lab / Steps / Step 5: Test before deploying. `ebook.md` lines 3789-3790.

```bash
make test CODE=starter
make test
```

## Listing 09

8.3 Lab / Steps / Step 6: Deploy. `ebook.md` lines 3805-3805.

```bash
make deploy
```

## Listing 12

8.3 Lab / Steps / Step 7: Run the quality gate. `ebook.md` lines 3839-3839.

```bash
make quality
```

## Listing 14

8.3 Lab / Steps / Step 8: Break the data on purpose. `ebook.md` lines 3856-3858.

```bash
BUCKET=$(terraform -chdir=terraform output -raw bucket)
aws s3 cp data/bad/claims_bad.jsonl "s3://$BUCKET/data/claims/zz_bad.jsonl"
make quality
```

## Listing 15

8.3 Lab / Steps / Step 8: Break the data on purpose. `ebook.md` lines 3864-3865.

```bash
aws s3 rm "s3://$BUCKET/data/claims/zz_bad.jsonl"
make quality
```

## Listing 16

8.3 Lab / Steps / Step 9: Publish the glossary. `ebook.md` lines 3871-3871.

```bash
make glossary
```

## Listing 17

8.3 Lab / Steps / Step 10: Ask a question. `ebook.md` lines 3879-3879.

```bash
make demo
```

## Listing 20

8.3 Lab / Steps / Step 10: Ask a question. `ebook.md` lines 3911-3911.

```bash
make demo Q="List the claim IDs filed more than 14 days after delivery."
```

## Listing 21

8.3 Lab / Steps / Step 10: Ask a question. `ebook.md` lines 3919-3919.

```bash
make demo Q="Which vehicle carried claim MF-CLM-000001?"
```

## Listing 22

8.3 Lab / Steps / Step 11: Evaluate known questions. `ebook.md` lines 3927-3927.

```bash
make evaluate
```

## Listing 23

8.3 Lab / Cleanup. `ebook.md` lines 3950-3950.

```bash
make destroy
```
