# Shell commands

Chapter 7. Review the source section and prerequisites before running any command.

## Listing 02

7.3 Lab / Steps / Step 1: Clone and set up. `ebook.md` lines 3101-3103.

```bash
cd fde-aws-07-rag
cp .env.example .env
make setup
```

## Listing 03

7.3 Lab / Steps / Step 1: Clone and set up. `ebook.md` lines 3109-3112.

```bash
AWS_REGION=us-east-1
EMBEDDING_MODEL_ID=amazon.titan-embed-text-v2:0
RERANK_MODEL_ID=cohere.rerank-v3-5:0
GENERATION_MODEL_ID=us.amazon.nova-2-lite-v1:0
```

## Listing 07

7.3 Lab / Steps / Step 5: Deploy and ingest. `ebook.md` lines 3159-3159.

```bash
make deploy
```

## Listing 12

7.3 Lab / Steps / Step 9: Check your work offline. `ebook.md` lines 3244-3244.

```bash
make test
```

## Listing 15

7.3 Lab / Steps / Step 11: Run the comparison. `ebook.md` lines 3283-3283.

```bash
make demo
```

## Listing 18

7.3 Lab / Cleanup. `ebook.md` lines 3344-3344.

```bash
make destroy
```
