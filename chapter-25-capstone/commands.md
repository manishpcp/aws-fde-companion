# Shell commands

Chapter 25. Review the source section and prerequisites before running any command.

## Listing 02

25.3 Lab / Steps / Step 1: Open and set up the capstone. `ebook.md` lines 11788-11790.

```bash
cd aws-fde-companion/chapter-25-capstone/lab
make setup
set -a; source .env; set +a
```

## Listing 03

25.3 Lab / Steps / Step 3: Confirm model access. `ebook.md` lines 11800-11802.

```bash
aws bedrock-runtime converse --region "$AWS_REGION" --model-id "$MODEL_ID" \
  --messages '[{"role":"user","content":[{"text":"Reply OK"}]}]' \
  --inference-config '{"maxTokens":1024}'
```

## Listing 04

25.3 Lab / Steps / Step 4: See the starter fail. `ebook.md` lines 11810-11810.

```bash
make test SRC=starter
```

## Listing 07

25.3 Lab / Steps / Step 6: Write the gate. `ebook.md` lines 11857-11857.

```bash
make test SRC=starter
```

## Listing 10

25.3 Lab / Steps / Step 9: Deploy. `ebook.md` lines 11929-11929.

```bash
make deploy
```

## Listing 11

25.3 Lab / Steps / Step 10: Demonstrate. `ebook.md` lines 11937-11937.

```bash
make demo
```

## Listing 12

25.3 Lab / Steps / Step 11: Evaluate. `ebook.md` lines 11945-11945.

```bash
make evaluate
```

## Listing 13

25.3 Lab / Steps / Step 13: Estimate cost. `ebook.md` lines 11970-11973.

```bash
read -r -p 'USD per million input tokens: ' price_in
read -r -p 'USD per million output tokens: ' price_out
.venv/bin/python scripts/cost.py --returns 150 \
  --price-in "$price_in" --price-out "$price_out"
```

## Listing 15

25.3 Lab / Cleanup. `ebook.md` lines 12031-12031.

```bash
make destroy
```
