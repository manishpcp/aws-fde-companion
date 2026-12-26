# Shell commands

Chapter 13. Review the source section and prerequisites before running any command.

## Listing 02

13.3 Lab / Steps / Step 1: Set up. `ebook.md` lines 6019-6021.

```bash
cd fde-aws-13-identity-access
cp .env.example .env
make setup
```

## Listing 09

13.3 Lab / Steps / Step 7: Test offline, then deploy. `ebook.md` lines 6208-6209.

```bash
make test
make deploy CODE=starter
```

## Listing 10

13.3 Lab / Steps / Step 8: Run the scenarios. `ebook.md` lines 6217-6217.

```bash
make demo
```

## Listing 12

13.3 Lab / Cleanup. `ebook.md` lines 6266-6266.

```bash
make destroy
```
