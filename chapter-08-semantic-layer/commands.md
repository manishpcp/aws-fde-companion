# Shell commands

Chapter 8. Review the source section and prerequisites before running any command.

## Listing 02

8.3 Lab / Steps / Step 1: Prepare the repository. `ebook.md` lines 3586-3590.

```bash
cp .env.example .env
python3 -m venv .venv
source .venv/bin/activate
make setup
aws sts get-caller-identity
```

## Listing 07

8.3 Lab / Steps / Step 5: Test before deploying. `ebook.md` lines 3698-3699.

```bash
make test CODE=starter
make test
```

## Listing 09

8.3 Lab / Steps / Step 6: Deploy. `ebook.md` lines 3714-3714.

```bash
make deploy
```

## Listing 12

8.3 Lab / Steps / Step 7: Run the quality gate. `ebook.md` lines 3748-3748.

```bash
make quality
```

## Listing 14

8.3 Lab / Steps / Step 8: Break the data on purpose. `ebook.md` lines 3765-3767.

```bash
BUCKET=$(terraform -chdir=terraform output -raw bucket)
aws s3 cp data/bad/claims_bad.jsonl "s3://$BUCKET/data/claims/zz_bad.jsonl"
make quality
```

## Listing 15

8.3 Lab / Steps / Step 8: Break the data on purpose. `ebook.md` lines 3773-3774.

```bash
aws s3 rm "s3://$BUCKET/data/claims/zz_bad.jsonl"
make quality
```

## Listing 16

8.3 Lab / Steps / Step 9: Publish the glossary. `ebook.md` lines 3780-3780.

```bash
make glossary
```

## Listing 17

8.3 Lab / Steps / Step 10: Ask a question. `ebook.md` lines 3788-3788.

```bash
make demo
```

## Listing 20

8.3 Lab / Steps / Step 10: Ask a question. `ebook.md` lines 3820-3820.

```bash
make demo Q="List the claim IDs filed more than 14 days after delivery."
```

## Listing 21

8.3 Lab / Steps / Step 10: Ask a question. `ebook.md` lines 3828-3828.

```bash
make demo Q="Which vehicle carried claim MF-CLM-000001?"
```

## Listing 22

8.3 Lab / Steps / Step 11: Evaluate known questions. `ebook.md` lines 3836-3836.

```bash
make evaluate
```

## Listing 23

8.3 Lab / Cleanup. `ebook.md` lines 3859-3859.

```bash
make destroy
```
