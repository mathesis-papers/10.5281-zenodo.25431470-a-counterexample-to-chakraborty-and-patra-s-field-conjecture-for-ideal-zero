"""Exhaust the ideal pairs and triples of F2[x,y]/(x,y)^2."""
from itertools import product
from functools import reduce

# Bits from low to high are the coefficients of 1, x, y.
ring = range(8)


def mul(a, b):
    return ((a & 1) * b) ^ ((b & 1) * (a & 6))


def is_ideal(s):
    return (0 in s and all(a ^ b in s for a in s for b in s)
            and all(mul(a, b) in s for a in s for b in ring))


ideals = []
for mask in range(256):
    subset = {i for i in ring if mask & (1 << i)}
    if is_ideal(subset):
        ideals.append(subset)
assert sorted(map(len, ideals)) == [1, 2, 2, 2, 4, 8]
assert mul(2, 2) == 0
print("6 ideals among 256 subsets, x is nonzero and x^2 = 0")
for k, expected in [(2, 27), (3, 203)]:
    # An ideal product vanishes iff each generating product vanishes.
    count = sum(all(reduce(mul, xs) == 0 for xs in product(*factors))
                for factors in product(ideals, repeat=k))
    assert count == expected
    print(f"k = {k}, ordered tuples with zero ideal product = {count}/{len(ideals)**k}")
