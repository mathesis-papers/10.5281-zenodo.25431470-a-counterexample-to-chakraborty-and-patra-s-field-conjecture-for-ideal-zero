"""Enumerate ideals of the two 128-element algebras in the lattice example."""
from itertools import product


def times(a, b):
    # Polynomial basis of F16 modulo T^4 + T + 1.
    c = 0
    while b:
        if b & 1:
            c ^= a
        a = (a << 1) ^ (19 if a & 8 else 0)
        b >>= 1
    return c


def trace(a):
    value = 0
    for _ in range(4):
        value ^= a
        a = times(a, a)
    assert value in (0, 1)
    return value


def multiply(a, b, alpha):
    # Low bit = scalar, next four = field, top two = W.
    z = times((a >> 1) & 15, (b >> 1) & 15)
    return ((a & 1) * b ^ (b & 1) * (a & 126)
            ^ (trace(z) << 5) ^ (trace(times(alpha, z)) << 6))


def enumerate_ideals(table):
    # Start at zero and close under sums with principal ideals.
    principals = set(map(frozenset, table))
    zero = frozenset([0])
    found, todo = {zero}, [zero]
    while todo:
        ideal = todo.pop()
        for other in principals:
            if other <= ideal:
                continue
            new = frozenset(a ^ b for a in ideal for b in other)
            if new not in found:
                found.add(new)
                todo.append(new)
    return found


def compute(alpha):
    ring = range(128)
    table = [[multiply(a, b, alpha) for b in ring] for a in ring]
    ideals = enumerate_ideals(table)
    count = sum(all(table[a][b] == 0 for a in i for b in j)
                for i, j in product(ideals, repeat=2))
    print(f"alpha = {alpha}, ideals = {len(ideals)}, zero pairs = {count}/{len(ideals)**2}")
    return ideals, count


assert times(6, 6) == 6 ^ 1
first, a = compute(6)  # T^2 + T
second, b = compute(2)  # T
assert first == second and len(first) == 72
assert (a, b) == (767, 762)
