import random
from fractions import Fraction
rng = random.Random(20463)
for _ in range(5000):
    Y = Fraction(rng.randint(10, 500), 1); l1 = Fraction(rng.randint(1, 30), 100); l0 = l1 + Fraction(rng.randint(1, 30), 100)
    assert Y * (1 - l1) - Y * (1 - l0) == Y * (l0 - l1) > 0
    B = Fraction(rng.randint(10, 500), 1); p1 = Fraction(rng.randint(1, 50), 10); p0 = p1 + Fraction(rng.randint(1, 50), 10)
    assert B / p1 - B / p0 == (B * (p0 - p1)) / (p0 * p1) > 0
    d = Fraction(rng.randint(1, 50), 10); dd = Fraction(rng.randint(1, 20), 10)
    q = Fraction(rng.randint(1, 50), 10); dq = Fraction(rng.randint(1, 20), 10)
    assert (d + dd) * (q + dq) - d * q == d * dq + q * dd + dd * dq > d * dq + q * dd
assert 100 * (1 - Fraction(1, 10)) - 100 * (1 - Fraction(3, 10)) == 20 and Fraction(60, 2) - Fraction(60, 3) == 10
print("HLTH-20463 VERIFY_ALL_PASS (5000 trials)")
