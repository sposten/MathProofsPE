#!/usr/bin/env python3
"""Verify numerical examples, counterexamples, invariants, and the
Fibonacci & Euclid Proof Portfolio for:
The "Pro Enough" Guide to Mathematical Proofs.

Standard library only. Run with:
    python3 code/verify_proofs.py
"""
from __future__ import annotations

import math
from fractions import Fraction


def is_prime(n: int) -> bool:
    """Deterministic trial-division primality check for moderate integers."""
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def fib_sequence(limit: int) -> list[int]:
    """Return [F_0, F_1, ..., F_limit] with F_0 = 0, F_1 = 1."""
    seq = [0, 1]
    while len(seq) <= limit:
        seq.append(seq[-1] + seq[-2])
    return seq[: limit + 1]


def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    """Return (g, x, y) such that a*x + b*y == g == gcd(a, b)."""
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    return old_r, old_s, old_t


def euclid_gcd_steps(a: int, b: int) -> tuple[int, int]:
    """Return (gcd(a, b), division_steps) while checking the loop invariant."""
    assert a > 0 and b > 0
    expected = math.gcd(a, b)
    steps = 0
    x, y = a, b
    while y != 0:
        assert math.gcd(x, y) == expected, "Loop invariant violated"
        prev_y = y
        x, y = y, x % y
        assert 0 <= y < prev_y, "Termination variant failed to decrease"
        steps += 1
    assert x == expected
    return x, steps


def binary_search_verified(arr: list[int], target: int) -> int:
    """Binary search with explicit loop-invariant assertions."""
    assert arr == sorted(arr), "Precondition failed: array must be sorted"
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        # Invariant: if target is in arr, its index lies in [lo, hi].
        if target in arr:
            idx = arr.index(target)
            assert lo <= idx <= hi, "Binary search invariant broken"
        mid = lo + (hi - lo) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    assert target not in arr, "Postcondition failed: missed existing target"
    return -1


def insertion_sort_verified(data: list[int]) -> list[int]:
    """Insertion sort with explicit loop-invariant assertions."""
    a = list(data)
    original_sorted = sorted(data)
    for i in range(1, len(a)):
        # Invariant: a[:i] is sorted and a is a permutation of data.
        assert a[:i] == sorted(a[:i])
        assert sorted(a) == original_sorted
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    assert a == original_sorted
    return a


def verify_part1_counterexamples() -> None:
    print("=== Part 1: Famous Counterexamples ===")
    # 1. Euler's prime-generating polynomial n^2 + n + 41
    for n in range(40):
        val = n * n + n + 41
        assert is_prime(val), f"Unexpected composite at n={n}: {val}"
    n40 = 40 * 40 + 40 + 41
    assert n40 == 1681 == 41 * 41 and not is_prime(n40)
    print(f"Euler n^2 + n + 41: prime for n=0..39; composite at n=40 ({n40} = 41 * 41)")

    # 2. Fermat number F_5 = 2^(2^5) + 1 = 2^32 + 1
    f_vals = [2 ** (2**k) + 1 for k in range(6)]
    for k in range(5):
        assert is_prime(f_vals[k]), f"F_{k} should be prime"
    f5 = f_vals[5]
    assert f5 == 4_294_967_297 == 641 * 6_700_417
    assert is_prime(641) and is_prime(6_700_417)
    print(f"Fermat F_0..F_4 prime; F_5 = {f5:,} = 641 * 6,700,417")

    # 3. Truth-table equivalence: (P => Q) <=> (~Q => ~P) and De Morgan
    for p in (False, True):
        for q in (False, True):
            imp = (not p) or q
            contrapos = q or (not p)
            assert imp == contrapos
            assert (not (p and q)) == ((not p) or (not q))
            assert (not (p or q)) == ((not p) and (not q))
    print("Truth-table checks: implication/contrapositive and De Morgan verified.")


def verify_part2_and_part3() -> None:
    print("\n=== Parts 2 & 3: Toolbox, Number Theory, Combinatorics ===")
    # Squares mod 4 are always 0 or 1
    for n in range(-500, 501):
        assert (n * n) % 4 in (0, 1)

    # Disproof counterexample: 2^n - 1 is not always prime when n is prime (n=11)
    m11 = 2**11 - 1
    assert m11 == 2047 == 23 * 89 and not is_prime(m11)
    print(f"Mersenne counterexample: 2^11 - 1 = {m11} = 23 * 89")

    # Euclid's prime construction counterexample to "p1*...*pk + 1 is always prime"
    prod6 = 2 * 3 * 5 * 7 * 11 * 13 + 1
    assert prod6 == 30_031 == 59 * 509 and not is_prime(prod6)
    print(f"Euclid product + 1 counterexample: 2*3*5*7*11*13 + 1 = {prod6:,} = 59 * 509")

    # Bezout's identity examples
    for a, b in [(252, 105), (99, 78), (377, 233)]:
        g, x, y = extended_gcd(a, b)
        assert g == math.gcd(a, b) and a * x + b * y == g
    g, x, y = extended_gcd(252, 105)
    print(f"Bezout check: 252*({x}) + 105*({y}) = {g}")

    # Double counting: sum C(n, k) = 2^n and Pascal's identity
    for n in range(1, 15):
        assert sum(math.comb(n, k) for k in range(n + 1)) == 2**n
        for k in range(1, n):
            assert math.comb(n, k) == math.comb(n - 1, k - 1) + math.comb(n - 1, k)

    # Epsilon-delta check for f(x) = 3x - 1 at x0 = 2, L = 5, delta = eps / 3
    for eps in [1.0, 0.1, 1e-3, 1e-6]:
        delta = eps / 3.0
        for frac in (-0.99, -0.5, 0.25, 0.99):
            x_val = 2.0 + frac * delta
            assert abs((3.0 * x_val - 1.0) - 5.0) < eps
    print("Modular squares, combinatorics, Bezout, and epsilon-delta verified.")


def verify_part4_invariants() -> None:
    print("\n=== Part 4: Software Verification & Loop Invariants ===")
    arr = [3, 7, 11, 18, 25, 31, 42, 56, 79, 94]
    for idx, val in enumerate(arr):
        assert binary_search_verified(arr, val) == idx
    for missing in (-5, 0, 12, 50, 100):
        assert binary_search_verified(arr, missing) == -1

    samples = [
        [],
        [42],
        [9, 4, 7, 1, 3, 8, 2],
        [5, 4, 3, 2, 1],
        [3, 1, 2, 3, 1],
    ]
    for sample in samples:
        assert insertion_sort_verified(sample) == sorted(sample)
    print("Binary search and insertion sort loop invariants verified.")


def verify_part5_fibonacci_euclid_portfolio() -> None:
    print("\n=== Part 5: The Fibonacci & Euclid Proof Portfolio ===")
    F = fib_sequence(50)

    # Proof 1 (§26): F_n is even iff 3 | n
    for n, val in enumerate(F):
        assert (val % 2 == 0) == (n % 3 == 0), f"Parity mismatch at n={n}"
    print("Proof 1 (§26) F_n even iff 3 | n: verified for n=0..50.")

    # Proof 2a (§27): Sum_{i=1..n} F_i = F_{n+2} - 1
    for n in range(1, 48):
        assert sum(F[1 : n + 1]) == F[n + 2] - 1

    # Proof 2b (§27): Cassini's Identity F_{n+1}*F_{n-1} - F_n^2 = (-1)^n
    for n in range(1, 49):
        lhs = F[n + 1] * F[n - 1] - F[n] * F[n]
        rhs = (-1) ** n
        assert lhs == rhs, f"Cassini failed at n={n}"
    print("Proof 2 (§27) Sum identity & Cassini's identity: verified for n=1..48.")

    # Proof 3 (§28): Binet's Formula & Golden-Ratio lower bound F_n >= phi^(n-2)
    sqrt5 = math.sqrt(5.0)
    phi = (1.0 + sqrt5) / 2.0
    psi = (1.0 - sqrt5) / 2.0
    for n in range(0, 45):
        binet = (phi**n - psi**n) / sqrt5
        assert round(binet) == F[n], f"Binet mismatch at n={n}"
        assert abs(binet - F[n]) <= max(1e-9, 1e-12 * F[n]), f"Binet rel drift at n={n}"
        if n >= 1:
            assert F[n] >= phi ** (n - 2) - 1e-12
    print(f"Proof 3 (§28) Binet's formula & F_n >= phi^(n-2): verified (phi={phi:.6f}).")

    # Proof 4 (§29): gcd(F_n, F_{n+1}) = 1
    for n in range(0, 50):
        assert math.gcd(F[n], F[n + 1]) == 1
    print("Proof 4 (§29) Consecutive Fibonacci numbers coprime: verified for n=0..49.")

    # Proof 5 (§30): Euclid's GCD step counts & Lame's Theorem
    # Consecutive Fibonacci inputs (F_{k+1}, F_k) take exactly k - 1 steps for k >= 2
    for k in range(2, 35):
        g, steps = euclid_gcd_steps(F[k + 1], F[k])
        assert g == 1
        assert steps == k - 1, f"Expected {k - 1} steps for (F_{k+1}, F_{k}), got {steps}"
        digits = len(str(F[k]))
        assert steps <= 5 * digits, f"Lame bound failed at k={k}"

    # Verify worst-case table for printing in §30
    g_demo, steps_demo = euclid_gcd_steps(F[12], F[11])
    print(
        f"Proof 5 (§30) Euclid on (F_12={F[12]}, F_11={F[11]}): "
        f"gcd={g_demo}, steps={steps_demo}, Lame bound=5*{len(str(F[11]))}={5 * len(str(F[11]))}"
    )

    # Also check a wider grid of pairs against Lame's 5*digits bound
    max_ratio = 0.0
    for b in range(1, 200):
        digits = len(str(b))
        for a in range(b, 200):
            _, steps = euclid_gcd_steps(a, b)
            assert steps <= 5 * digits
            max_ratio = max(max_ratio, steps / digits)
    print(f"Lame's theorem verified on all 1 <= b <= a < 200 (max steps/digit = {max_ratio:.2f} <= 5).")


def verify_appendix_d_exercises() -> None:
    print("\n=== Appendix D: Exercise Spot Checks ===")
    # Sum of first n odd integers equals n^2
    for n in range(1, 50):
        assert sum(2 * k - 1 for k in range(1, n + 1)) == n * n

    # Sum of cubes = (n(n+1)/2)^2
    for n in range(1, 30):
        assert sum(k**3 for k in range(1, n + 1)) == (n * (n + 1) // 2) ** 2

    # n^3 - n is always divisible by 6
    for n in range(-100, 101):
        assert (n**3 - n) % 6 == 0

    # Postage stamp problem (strong induction): every amount >= 8 = 3a + 5b
    for amount in range(8, 200):
        found = any((amount - 5 * b) % 3 == 0 for b in range(amount // 5 + 1))
        assert found, f"Cannot make {amount} cents with 3c and 5c stamps"

    # Divisibility by 5: F_n divisible by 5 iff 5 | n
    F = fib_sequence(40)
    for n, val in enumerate(F):
        assert (val % 5 == 0) == (n % 5 == 0)

    # Sum of squares of first n Fibonacci numbers = F_n * F_{n+1}
    for n in range(1, 35):
        assert sum(F[i] ** 2 for i in range(1, n + 1)) == F[n] * F[n + 1]

    # Exact rational check: 1/(1*2) + 1/(2*3) + ... + 1/(n(n+1)) = n/(n+1)
    for n in range(1, 30):
        s = sum(Fraction(1, k * (k + 1)) for k in range(1, n + 1))
        assert s == Fraction(n, n + 1)

    print("All Appendix D exercise identities verified.")


def main() -> None:
    verify_part1_counterexamples()
    verify_part2_and_part3()
    verify_part4_invariants()
    verify_part5_fibonacci_euclid_portfolio()
    verify_appendix_d_exercises()
    print("\nALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
