# Square-lattice site percolation: an exact lower bound

The submitted integer cones certify
**p_c ≥ 302622287/543514296 = 0.55678809044610668345…**.
The matching-lattice open parameter in the file is its complement,
`240892009/543514296`. The official checker accepted all 128 closure
instances: **L3, raw score 31.8685**. This improves the frozen benchmark
of 0.5567; it is not a claim to a current record.

## Reproduce

Use Python 3.10 or later, standard library only. Run from this directory.
Set `TASK` to the official `site-percolation-square` task root, outside
this package. Verification requires only `submission/certificate.json`.

```sh
RSI_CHECK_WORKERS=2 python3 -I "$TASK/tests/check.py" submission
python3 -I generate_certificate.py --output regenerated
cmp submission/certificate.json regenerated/certificate.json
python3 -I screen_three.py
```

`generate_certificate.py` finds the rational bracket by mediants, rounds the
lower ray down using an integer binary search and tests all increasing events
at the two received endpoints. With no arguments it writes to `submission/`.
`screen_three.py` is an optional negative search, not needed to prove the
bound. `Proof.md` derives the invariant and gives an independent analytic
domination proof. `check_output.txt` contains the unedited checker verdict;
`notes.md` summarizes the construction and `log.md` records the search and
verification details.
