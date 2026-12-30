#!/usr/bin/env python3
"""Verify the three maximal-determinant records in certificates/.

Each certificate holds a +/-1 matrix under `witness: data:` and the claimed
|det| under `value:`. For every record this checks the matrix is square with
entries only +1/-1, computes its determinant exactly by two unrelated
methods -- fraction-free Bareiss elimination, and elimination modulo several
primes recombined by CRT -- and confirms both agree with each other, with
the closed form, with the certificate, and beat the previous record.
Standard library only:  python3 verify.py
"""

import sys
from math import isqrt, prod
from pathlib import Path

CERT_DIR = Path(__file__).parent / "certificates" / "hadamard-maxdet"

# (order, coefficient, base, base exponent, power of two, previous coefficient)
# |det| = coefficient * base**base_exponent * 2**power_of_two
RECORDS = [
    (81, 236, 20, 39, 80, 208),
    (109, 387, 27, 53, 108, 378),
    (117, 341, 29, 57, 116, 339),
]

# Distinct Mersenne primes; their product exceeds twice the Hadamard bound
# n**(n/2) here (asserted below), so residues fix the signed determinant.
PRIMES = [2**31 - 1, 2**61 - 1, 2**89 - 1, 2**107 - 1, 2**127 - 1]


def load_certificate(order):
    """Return (matrix, claimed_value) from the order's certificate.

    Hand-parsed YAML: matrix rows are the '+'/'-' lines after 'data: |'.
    """
    (path,) = CERT_DIR.glob(f"hadamard-maxdet-{order}-lower-*.yml")
    rows, value, in_data = [], None, False
    for line in path.read_text().splitlines():
        stripped = line.strip()
        if stripped.startswith("value:"):
            value = int(stripped.removeprefix("value:"))
        elif stripped == "data: |":
            in_data = True
        elif in_data and stripped and set(stripped) <= {"+", "-"}:
            rows.append([1 if ch == "+" else -1 for ch in stripped])
        elif in_data and rows:
            break  # first non-matrix line after the block ends it
    return rows, value


def det_bareiss(matrix):
    """Exact determinant by fraction-free (Bareiss) elimination."""
    a = [row[:] for row in matrix]
    n, sign, prev = len(a), 1, 1
    for k in range(n - 1):
        if a[k][k] == 0:  # swap in a lower row with a nonzero pivot
            swap = next((i for i in range(k + 1, n) if a[i][k]), None)
            if swap is None:
                return 0
            a[k], a[swap] = a[swap], a[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                # Exact division: this is what keeps the entries integral.
                a[i][j] = (a[i][j] * a[k][k] - a[i][k] * a[k][j]) // prev
        prev = a[k][k]
    return sign * a[n - 1][n - 1]


def det_mod(matrix, p):
    """Determinant modulo prime p by Gaussian elimination."""
    a = [[x % p for x in row] for row in matrix]
    n, det = len(a), 1
    for k in range(n):
        pivot = next((i for i in range(k, n) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            det = -det
        det = det * a[k][k] % p
        inv = pow(a[k][k], -1, p)
        for i in range(k + 1, n):
            if a[i][k]:
                factor = a[i][k] * inv % p
                a[i][k:] = [(x - factor * y) % p
                            for x, y in zip(a[i][k:], a[k][k:])]
    return det % p


def det_modular(matrix):
    """Exact determinant from residues mod PRIMES, via CRT."""
    # Hadamard's inequality bounds |det| <= n**(n/2); the modulus must
    # exceed twice that so the signed value is recovered unambiguously.
    n = len(matrix)
    assert prod(PRIMES) > 2 * (isqrt(n**n) + 1)
    x, modulus = 0, 1
    for p in PRIMES:
        residue = det_mod(matrix, p)
        step = (residue - x) * pow(modulus, -1, p) % p
        x += modulus * step
        modulus *= p
    return x - modulus if x > modulus // 2 else x


def check(record):
    order, coeff, base, base_exp, two_exp, previous = record
    matrix, claimed = load_certificate(order)
    square = (len(matrix) == order
              and all(len(row) == order for row in matrix)
              and all(entry in (1, -1) for row in matrix for entry in row))
    if not square:
        print(f"{order} x {order}\nnot a {order}x{order} +/-1 matrix:  False")
        return False

    det_bareiss_abs = abs(det_bareiss(matrix))
    det_modular_abs = abs(det_modular(matrix))
    formula = coeff * base**base_exp * 2**two_exp
    gain = (coeff / previous - 1) * 100

    checks = [
        ("Bareiss and modular agree", det_bareiss_abs == det_modular_abs),
        (f"equals {coeff} * {base}^{base_exp} * 2^{two_exp}",
         det_bareiss_abs == formula),
        ("equals certificate value", det_bareiss_abs == claimed),
        (f"above the record of {previous}", coeff > previous),
    ]
    print(f"{order} x {order}")
    print(f"|det| = {det_bareiss_abs}")
    for label, ok in checks:
        suffix = f" (+{gain:.4f}%)" if label.startswith("above") else ""
        print(f"{label + ':':<30}{ok}{suffix}")
    return all(ok for _, ok in checks)


def main():
    results = []
    for i, record in enumerate(RECORDS):
        if i:
            print()
        results.append(check(record))
    print()
    print("All records verified." if all(results) else "VERIFICATION FAILED.")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
