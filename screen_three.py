"""Exact necessary-condition screen for connected three-site templates and edge subsets."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import prod


def adjacent(left, right):
    return max(abs(left[axis] - right[axis]) for axis in (0, 1)) == 1


def templates():
    origin = (0, 0)
    sites = set(product(range(-2, 3), repeat=2)) - {origin}
    for second, third in permutations(sorted(sites), 2):
        template = (origin, second, third)
        if sum(adjacent(*pair) for pair in combinations(template, 2)) < 2:
            continue
        images = (tuple((sx * point[axis], sy * point[1 - axis]) for point in template)
                  for axis, sx, sy in product((0, 1), (-1, 1), (-1, 1)))
        if template == min(images):
            yield template


def determinant(left, right):
    return left[0] * right[1] - left[1] * right[0]


def geometries(template):
    contacts = {}
    for vector in product(range(-3, 4), repeat=2):
        if vector <= (0, 0):
            continue
        pairs = [(first, second) for first, left in enumerate(template) for second, right in enumerate(template)
                 if adjacent(left, (right[0] + vector[0], right[1] + vector[1]))]
        if pairs:
            contacts[vector] = pairs
    differences = [(left[0] - right[0], left[1] - right[1]) for left, right in combinations(template, 2)]
    for east, north in combinations(contacts, 2):
        area = abs(determinant(east, north))
        if area and all(determinant(delta, north) % area or determinant(east, delta) % area
                        for delta in differences):
            yield contacts[east], contacts[north]


def core(template, mask):
    if mask.bit_count() == 2:
        first, second = [index for index in range(3) if mask & (1 << index)]
        if not adjacent(template[first], template[second]):
            return 1 << first
    return mask


def relations(edges, cores):
    for size in range(1, len(edges) + 1):
        for subset in combinations(edges, size):
            matrix = tuple(tuple(any(left & (1 << first) and right & (1 << second)
                                     for first, second in subset) for right in cores) for left in cores)
            yield matrix, tuple(zip(*matrix))


def upsets():
    for flags in range(1, 255):
        included = {mask for mask in range(8) if flags & (1 << mask)}
        if all(mask | bit in included for mask in included for bit in (1, 2, 4)):
            yield included


def event_mass(event, numerators, denominator):
    return sum(prod(value if mask & (1 << index) else denominator - value
                    for index, value in enumerate(numerators)) for mask in event)


def screen(bound):
    target, base = bound.numerator, bound.denominator
    weights = [(base - target)**mask.bit_count() * target**(3 - mask.bit_count()) for mask in range(8)]
    total = base**3
    events = [(event, event_mass(event, (target,) * 3, base)) for event in upsets()]
    counts = Counter()

    def root_passes(matrix):
        return sum(weight for weight, hit in zip(weights, matrix[7]) if hit) >= target * base**2

    def first_step(matrices):
        hits = [[sum(weight for weight, hit in zip(weights, row) if hit) for row in matrix]
                for matrix in matrices]
        for incoming, matrix in enumerate(matrices):
            allowed = [idx for idx, hit in enumerate(matrix[7]) if hit]
            mass = sum(weights[idx] for idx in allowed)
            children = [idx for idx in range(4) if idx != (incoming ^ 1)]
            for event, benchmark in events:
                actual = sum(weights[idx] * event_mass(event, [hits[child][idx] for child in children], total)
                             for idx in allowed)
                if actual < mass * benchmark * total**2:
                    return False
        return True

    for template in templates():
        counts['ordered shapes'] += 1
        cores = [core(template, mask) for mask in range(8)]
        for east, north in geometries(template):
            counts['bases'] += 1
            counts['edge choices'] += (2**len(east) - 1) * (2**len(north) - 1)
            lists = [[pair for pair in relations(edges, cores) if all(map(root_passes, pair))]
                     for edges in (east, north)]
            for horizontal, vertical in product(*lists):
                counts['root successes'] += 1
                counts['first-step successes'] += first_step(horizontal + vertical)
    print(bound, dict(counts))


if __name__ == '__main__':
    for value in ('0.556789', '0.55856'):
        screen(Fraction(value))
