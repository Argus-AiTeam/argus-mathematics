"""Helpers for verify_short_arc.py.

Excerpt of the original project module: only the definitions the published
scripts here use, copied verbatim.
"""

from math import isqrt


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def normalize(polynomial, p=None):
    if p is not None:
        polynomial = {e: c % p for e, c in polynomial.items()}
    return {e: c for e, c in polynomial.items() if c}


def add(left, right, p=None):
    result = dict(left)
    for exponent, coefficient in right.items():
        result[exponent] = result.get(exponent, 0) + coefficient
    return normalize(result, p)


def scale(polynomial, coefficient, p=None):
    return normalize({e: c * coefficient for e, c in polynomial.items()}, p)


def multiply(left, right, p=None):
    result = {}
    for e, c in left.items():
        for f, d in right.items():
            exponent = tuple(x + y for x, y in zip(e, f))
            result[exponent] = result.get(exponent, 0) + c * d
    return normalize(result, p)


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def residue_order(p, r):
    value = 1
    for order in range(1, r):
        value = value * p % r
        if value == 1:
            return order
    raise ValueError("The residue is not a unit")


def check_parameters(p, r):
    if r <= 32 or p <= 16:
        raise ValueError("Collision transfer requires r>32 and p>16")
    if not is_prime(p) or not is_prime(r):
        raise ValueError("Both collision-transfer parameters must be prime")
    if p == r or residue_order(p, r) != r - 1:
        raise ValueError("Phi_r must be irreducible in characteristic p")


def cyclic_product(differences, r):
    result = {0: 1}
    for a, b in differences:
        updated = {}
        for exponent, coefficient in result.items():
            for other, sign in ((a, 1), (b, -1)):
                index = (exponent + other) % r
                updated[index] = updated.get(index, 0) + sign * coefficient
        result = {e: c for e, c in updated.items() if c}
    return result
