"""Find the two-site endpoint by exact comparisons and write the cone generators."""

import argparse
import json
from fractions import Fraction
from itertools import product
from math import prod
from pathlib import Path


def fixed_polynomial(bound, ray):
    return ray * (bound * ray**2 + 2 - bound) - (bound * ray**2 + 1 - bound)


def slack(bound, ray):
    closed = 1 - bound
    return closed**2 * (1 + bound * ray) - bound**3 - (bound * ray + closed) * bound**4


def admissible_endpoint(bound):
    """Compare against the zero of the linear slack, without computing the cubic root."""
    if bound <= Fraction(1, 2):
        return True
    if bound >= Fraction(3, 5):
        return False
    intercept = slack(bound, 0)
    threshold = -intercept / (slack(bound, 1) - intercept)
    return fixed_polynomial(bound, threshold) <= 0


def neighbors(limit):
    lower, upper = Fraction(0), Fraction(1)
    while lower.denominator + upper.denominator <= limit:
        middle = Fraction(lower.numerator + upper.numerator, lower.denominator + upper.denominator)
        if admissible_endpoint(middle):
            lower = middle
        else:
            upper = middle
    return lower, upper


def lower_ray(bound, denominator=10**24):
    left, right = 0, denominator
    while right - left > 1:
        mid = (left + right) // 2
        if fixed_polynomial(bound, Fraction(mid, denominator)) <= 0:
            left = mid
        else:
            right = mid
    return [left, denominator, denominator]


def verify_domination(bound, ray):
    """Independent up-set test using probabilities of the eight exact outcomes."""
    opened = 1 - bound
    high = 1 - bound**2
    states = [(opened, opened, high), (high, high, opened), (high, high, high)]
    weights = (bound, bound * ray, opened)
    cube = range(8)

    def probability(params, mask):
        return prod(prob if mask & (1 << pos) else 1 - prob for pos, prob in enumerate(params))

    def excess(mask):
        mixed = sum(weight * probability(params, mask) for weight, params in zip(weights, states))
        return mixed / sum(weights) - probability((bound,) * 3, mask)

    difference = list(map(excess, cube))
    gaps = []
    for bits in product((0, 1), repeat=8):
        if not 0 < sum(bits) < 8:
            continue
        if all(bits[mask] <= bits[mask | bit] for mask in cube for bit in (1, 2, 4)):
            gaps.append(sum(delta * bit for delta, bit in zip(difference, bits)))
    assert len(gaps) == 18 and min(gaps) >= 0
    return min(gaps)


def certificate(bound):
    low = lower_ray(bound)
    ray = Fraction(low[0], low[1])
    assert fixed_polynomial(bound, ray) <= 0 and slack(bound, ray) >= 0
    assert ray < 1 / (1 + bound) and 1 - bound**2 >= bound
    for endpoint in (ray, 1):
        print('U endpoint', endpoint, 'minimum probability surplus', float(verify_domination(bound, endpoint)))
    high = [bound.denominator, bound.numerator, bound.numerator]
    unit = [1, 1, 1]

    def reflect(vector):
        return [vector[1], vector[0], vector[2]]

    sent = {name: [low, high] if name in 'EN' else [reflect(low), reflect(high)] for name in 'ENWS'}
    received = {name: [reflect(low), unit] if name in 'EN' else [low, unit] for name in 'ENWS'}
    return {'p': str(1 - bound), 'M': [[1, -1], [1, 1]], 'template': [[0, 0], [0, 1]],
            'core_rule': 'first', 'cones': {'S': sent, 'U': received}}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=Path('submission'))
    args = parser.parse_args()
    lower, upper = neighbors(999_999_999)
    print('Farey bracket:', lower, upper)
    assert lower > Fraction(275368476, 494566031)
    result = certificate(lower)
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / 'certificate.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
