# Construction and verification log

## 2026-12-13 — Two-site endpoint

The starting construction used `275368476/494566031` and an interval of
sent likelihood ratios. Rather than round a floating-point root, eliminate
the ray from the binding tests by comparing the zero of the affine slack
with the root of the closure cubic. Follow the rational mediants with a
nine-digit denominator cap. The final lower and upper neighbours are
`302622287/543514296` and `329876098/592462561`. Rounding the permitted
lower ray down to a multiple of `10^-24` leaves a strictly positive slack.
The two exact up-set checks have minimum probability surpluses approximately
`4.36798577667912e-18` and `0.023825262924125748` respectively. No tolerance
is supplied to the checker.

## Three-site restricted-edge screen

At each target, enumerate ordered connected three-site templates up to
translation and the eight square symmetries. With the first site at the
origin, the other sites lie in `[-2,2]^2`. Both core rules agree: the only
disconnected nonempty open set consists of two singletons, with the same
tie break. Any coarse step with a contact lies in `[-3,3]^2`. Identify
signed permutations of the two coarse basis vectors, check disjointness
by determinants, and try all nonempty subsets of the available contacts
in each direction. Use all eight block configurations directly, including
the empty one, with integer weights. The first-step test is (D) for the
compulsory root-to-child message, in every entry direction.

| Target x | Ordered shapes | Template/basis pairs | Edge choices | Pass root | Also pass first step |
|---|---:|---:|---:|---:|---:|
| 0.556789 | 18 | 465 | 9639 | 648 | 0 |
| 0.55856 | 18 | 465 | 9639 | 648 | 0 |

These are finite screens at two specified rationals, not an exclusion of
other parameters, disconnected templates or larger blocks. Counts need
not be symmetry-inequivalent after forgetting the template ordering.

## Official verification

Python 3.13.13, original task checker, two workers. From the package root:

```sh
RSI_CHECK_WORKERS=2 python3 -I "$TASK/tests/check.py" submission | tee check_output.txt
```

- Checker SHA-256: `a111216ba7a885c071c5871e22adb9686ca8b5457e7cddd35f75bc3f68b5def7`
- Certificate SHA-256: `960a5851930e4c3115a4153fdc416db5c8f957154aa0cd9ab05a4128daf14869`
- Built-in records `9462f211ec4a`; 3 nonempty types, 32 sent and 96 received closure products.
- Verdict: valid, L3, raw 31.8685. The separate judge interpolation gives
  `20 + (31.8685 - 30) × 80/70 = 22.13542857…` points; this is a conversion,
  not a second checker invocation or an online submission.
