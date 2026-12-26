# Shell commands

Chapter 19. Review the source section and prerequisites before running any command.

## Listing 02

19.3 Lab / Step 1: Set up. `ebook.md` lines 8900-8903.

```bash
cd fde-aws-19-observability
cp .env.example .env
make setup
make test
```

## Listing 08

19.3 Lab / Step 4: Deploy. `ebook.md` lines 8993-8993.

```bash
make deploy
```

## Listing 09

19.3 Lab / Step 5: Establish a baseline. `ebook.md` lines 9003-9004.

```bash
make demo
make canary
```

## Listing 11

19.3 Lab / Step 7: Incident one, the tool failure. `ebook.md` lines 9039-9040.

```bash
make inject MODE=tool_timeout
make demo
```

## Listing 12

19.3 Lab / Step 7: Incident one, the tool failure. `ebook.md` lines 9052-9053.

```bash
make recover
make canary
```

## Listing 13

19.3 Lab / Step 8: Incident two, the quiet one. `ebook.md` lines 9063-9064.

```bash
make inject MODE=prompt_drift
make canary
```

## Listing 14

19.3 Lab / Step 8: Incident two, the quiet one. `ebook.md` lines 9074-9075.

```bash
make recover
make canary
```

## Listing 15

19.3 Lab / Cleanup. `ebook.md` lines 9106-9106.

```bash
make destroy
```
