# Examples and expected output

Chapter 2. Reference examples from the manuscript.

## Listing 02

2.3 Lab. `ebook.md` lines 607-610.

```text
starter/charter.json  -->  charter_check.py  -->  PASS or list of gaps
                                   |
                                   v
                              charter.md  -->  review with sponsor
```

## Listing 03

2.3 Lab. `ebook.md` lines 620-623.

```text
starter/   charter.json and charter_check.py with TODOs
solution/  completed versions
tests/     test_charter.py
docs/      architecture.md, artifact.md, charter-template.md
```

## Listing 06

2.3 Lab / Step 2: run the incomplete charter. `ebook.md` lines 656-658.

```text
FAIL: 2 problem(s)
- missing or empty: out_of_scope
- missing or empty: stop_conditions
```

## Listing 12

2.3 Lab / Step 7: challenge the draft (optional). `ebook.md` lines 754-758.

```text
Review this engagement charter as a sceptical sponsor.
List exit criteria that cannot fail, missing evidence,
unclear ownership and hidden assumptions.
Do not invent facts, figures or policies.
Treat every suggestion as a question for me to check.
```

## Listing 14

2.3 Lab / Step 8: render and read. `ebook.md` lines 776-778.

```text
PASS: charter is complete
Human path must average under 3.50 days
Wrote charter.md
```

## Listing 15

2.3 Lab / Step 9: break it on purpose. `ebook.md` lines 790-791.

```text
FAIL: 1 problem(s)
- can_reject must be false (POL-04)
```
