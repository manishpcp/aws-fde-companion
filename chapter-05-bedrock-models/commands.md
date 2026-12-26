# Shell commands

Chapter 5. Review the source section and prerequisites before running any command.

## Listing 02

5.3 Lab / Step 1: Set up and test offline. `ebook.md` lines 2134-2136.

```bash
cd fde-aws-05-bedrock-models
make setup
make test
```

## Listing 03

5.3 Lab / Step 1: Set up and test offline. `ebook.md` lines 2144-2147.

```bash
AWS_REGION=us-east-1
MODEL_ID_A=us.amazon.nova-2-lite-v1:0
MODEL_ID_B=us.anthropic.claude-haiku-5-5
MODEL_ID_C=us.anthropic.claude-sonnet-5-6
```

## Listing 04

5.3 Lab / Step 2: Enable first use. `ebook.md` lines 2155-2160.

```bash
set -a; . ./.env; set +a
for id in "$MODEL_ID_A" "$MODEL_ID_B" "$MODEL_ID_C"; do
  aws bedrock-runtime converse --region "$AWS_REGION" --model-id "$id" \
    --messages '[{"role":"user","content":[{"text":"Reply with OK"}]}]' \
    --query 'stopReason'
done
```

## Listing 05

5.3 Lab / Step 4: Deploy the profiles and role. `ebook.md` lines 2184-2184.

```bash
make deploy
```

## Listing 07

5.3 Lab / Step 4: Deploy the profiles and role. `ebook.md` lines 2204-2206.

```bash
aws bedrock list-inference-profiles --region "$AWS_REGION" \
  --type-equals APPLICATION \
  --query 'inferenceProfileSummaries[].[inferenceProfileName,status]'
```

## Listing 12

5.3 Lab / Step 8: Run the benchmark. `ebook.md` lines 2296-2296.

```bash
make demo
```

## Listing 13

5.3 Lab / Step 8: Run the benchmark. `ebook.md` lines 2304-2305.

```bash
make test IMPL=starter
make demo IMPL=starter
```

## Listing 14

5.3 Lab / Cleanup. `ebook.md` lines 2349-2350.

```bash
make destroy
rm -rf results .venv
```
