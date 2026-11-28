# KeyReach

Fit a single-row keypad by learning transition frequencies from a sequence and searching every arrangement of up to six symbols. Travel is the sum of adjacent key distances. Ties favor the first optimal permutation in input order. The demo reduces travel from 59 to 17. Tests include 40 seeded reference comparisons and a 50,000-symbol input. Travel is evaluated on the supplied sequence and does not measure human typing speed.

From this folder, run the demo and test suite with Python 3.12 or 3.13. Both use only the standard library.

```sh
python3 app.py < example.json
python3 -m unittest discover -v
```

The CLI reads JSON on standard input and writes its result as JSON. Invalid input produces a JSON error on standard error and exit status 2. Maximum request size is 64 KiB.
