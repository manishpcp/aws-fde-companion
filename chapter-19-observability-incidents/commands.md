# Shell commands

Chapter 19. Review the source section and prerequisites before running any command.

## Listing 02

19.3 Lab / Step 1: Set up. `ebook.md` lines 9078-9081.

```bash
cd fde-aws-19-observability
cp .env.example .env
make setup
make test
```

## Listing 08

19.3 Lab / Step 4: Deploy. `ebook.md` lines 9171-9171.

```bash
make deploy
```

## Listing 09

19.3 Lab / Step 5: Establish a baseline. `ebook.md` lines 9181-9182.

```bash
make demo
make canary
```

## Listing 11

19.3 Lab / Step 7: Incident one, the tool failure. `ebook.md` lines 9217-9218.

```bash
make inject MODE=tool_timeout
make demo
```

## Listing 12

19.3 Lab / Step 7: Incident one, the tool failure. `ebook.md` lines 9230-9231.

```bash
make recover
make canary
```

## Listing 13

19.3 Lab / Step 8: Incident two, the quiet one. `ebook.md` lines 9241-9242.

```bash
make inject MODE=prompt_drift
make canary
```

## Listing 14

19.3 Lab / Step 8: Incident two, the quiet one. `ebook.md` lines 9252-9253.

```bash
make recover
make canary
```

## Listing 15

19.3 Lab / Cleanup. `ebook.md` lines 9284-9284.

```bash
make destroy
```
