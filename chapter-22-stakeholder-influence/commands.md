# Shell commands

Chapter 22. Review the source section and prerequisites before running any command.

## Listing 02

22.3 Lab: build an ROI calculator / Step 1: set up. `ebook.md` lines 10254-10254.

```bash
make setup
```

## Listing 06

22.3 Lab: build an ROI calculator / Step 6: test your work. `ebook.md` lines 10350-10350.

```bash
make test SRC=starter
```

## Listing 07

22.3 Lab: build an ROI calculator / Step 8: run the report. `ebook.md` lines 10370-10370.

```bash
make demo SRC=starter
```

## Listing 09

22.3 Lab: build an ROI calculator / Step 9: find the conditions for success. `ebook.md` lines 10408-10409.

```bash
cp data/assumptions.json /tmp/pilot.json
.venv/bin/python solution/roi.py /tmp/pilot.json
```

## Listing 10

22.3 Lab: build an ROI calculator / Cleanup. `ebook.md` lines 10433-10433.

```bash
rm -rf .venv .pytest_cache /tmp/pilot.json
```
