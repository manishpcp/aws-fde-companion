# Shell commands

Chapter 14. Review the source section and prerequisites before running any command.

## Listing 02

14.3 Lab / Step 1: set up and run the tests. `ebook.md` lines 6637-6639.

```bash
cd fde-aws-14-guardrails-policy
make setup
make test
```

## Listing 07

14.3 Lab / Step 5: close the agent loop. `ebook.md` lines 6707-6707.

```bash
make test SRC=starter
```

## Listing 08

14.3 Lab / Step 6: deploy in observation mode. `ebook.md` lines 6719-6719.

```bash
make deploy MODE=LOG_ONLY
```

## Listing 10

14.3 Lab / Step 7: attack without enforcement. `ebook.md` lines 6746-6746.

```bash
make attack SRC=starter
```

## Listing 11

14.3 Lab / Step 8: enforce. `ebook.md` lines 6756-6757.

```bash
make deploy
make attack SRC=starter
```

## Listing 13

14.3 Lab / Step 9: run the agent. `ebook.md` lines 6774-6774.

```bash
make demo SRC=starter
```

## Listing 15

14.3 Lab / Step 9: run the agent. `ebook.md` lines 6809-6809.

```bash
make destroy
```
