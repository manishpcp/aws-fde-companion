# Examples and expected output

Chapter 8. Reference examples from the manuscript.

## Listing 03

8.3 Lab / Steps / Step 1: Prepare the repository. `ebook.md` lines 3687-3688.

```text
AWS_REGION=us-east-1
MODEL_ID=us.amazon.nova-2-lite-v1:0
```

## Listing 08

8.3 Lab / Steps / Step 5: Test before deploying. `ebook.md` lines 3798-3799.

```text
Ran 6 tests
OK
```

## Listing 13

8.3 Lab / Steps / Step 7: Run the quality gate. `ebook.md` lines 3845-3846.

```text
claims: PASS: IsPrimaryKey "claim_id"
claims: PASS: ColumnValues "amount_inr" > 0
```

## Listing 19

8.3 Lab / Steps / Step 10: Ask a question. `ebook.md` lines 3898-3903.

```text
SELECT sum(c.amount_inr)
FROM claims c
JOIN customers cu ON c.customer_id = cu.customer_id
WHERE cu.country = 'DE'
LIMIT 100
63000
```
