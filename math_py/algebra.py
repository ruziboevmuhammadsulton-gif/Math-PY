"""Algebra, root-finding, and linear system solvers."""

from __future__ import annotations

import cmath
import math
from typing import Callable, List, Sequence, Tuple, Union

Number = Union[float, complex]


def solve_quadratic(a: float, b: float, c: float) -> Tuple[float, List[Number]]:
    """Solve a*x^2 + b*x + c = 0, supporting both real and complex roots.

    Returns (discriminant, roots).
    """
    if a == 0:
        if b == 0:
            raise ValueError("Coefficients a and b cannot both be zero.")
        return 0.0, [-c / b]

    d = b * b - 4 * a * c
    if d > 0:
        sqrt_d = math.sqrt(d)
        roots: List[Number] = sorted([(-b - sqrt_d) / (2 * a), (-b + sqrt_d) / (2 * a)])
        return d, roots
    if d == 0:
        return d, [-b / (2 * a)]
    sqrt_d = cmath.sqrt(d)
    return d, [(-b - sqrt_d) / (2 * a), (-b + sqrt_d) / (2 * a)]


def solve_linear_system(matrix: Sequence[Sequence[float]], rhs: Sequence[float]) -> List[float]:
    """Solve A*x = b for an n x n system using Gaussian elimination with partial pivoting."""
    n = len(matrix)
    if n == 0 or len(rhs) != n or any(len(row) != n for row in matrix):
        raise ValueError("Matrix must be non-empty square (n x n) matching rhs length.")

    aug = [list(map(float, matrix[i])) + [float(rhs[i])] for i in range(n)]

    for col in range(n):
        pivot_row = max(range(col, n), key=lambda r: abs(aug[r][col]))
        if abs(aug[pivot_row][col]) < 1e-12:
            raise ValueError("System is singular or has infinitely many solutions.")
        aug[col], aug[pivot_row] = aug[pivot_row], aug[col]

        pivot = aug[col][col]
        for j in range(col, n + 1):
            aug[col][j] /= pivot

        for r in range(n):
            if r != col:
                factor = aug[r][col]
                for j in range(col, n + 1):
                    aug[r][j] -= factor * aug[col][j]

    return [aug[i][n] for i in range(n)]


def arithmetic_progression(a1: float, d: float, n: int) -> Tuple[float, float]:
    """Return (a_n, S_n) for an arithmetic progression."""
    if n < 1:
        raise ValueError("n must be >= 1.")
    an = a1 + (n - 1) * d
    sn = (n / 2.0) * (a1 + an)
    return an, sn


def geometric_progression(a1: float, r: float, n: int) -> Tuple[float, float]:
    """Return (a_n, S_n) for a geometric progression."""
    if n < 1:
        raise ValueError("n must be >= 1.")
    an = a1 * (r ** (n - 1))
    sn = a1 * n if r == 1 else a1 * (1 - r**n) / (1 - r)
    return an, sn


def bisection_root(
    f: Callable[[float], float], a: float, b: float, tol: float = 1e-9, max_iter: int = 200
) -> float:
    """Find a root of f(x) = 0 on [a, b] using the bisection method."""
    fa, fb = f(a), f(b)
    if fa == 0:
        return a
    if fb == 0:
        return b
    if fa * fb > 0:
        raise ValueError("f(a) and f(b) must have opposite signs.")

    lo, hi = a, b
    for _ in range(max_iter):
        mid = 0.5 * (lo + hi)
        fmid = f(mid)
        if abs(fmid) < tol or 0.5 * (hi - lo) < tol:
            return mid
        if fa * fmid < 0:
            hi, fb = mid, fmid
        else:
            lo, fa = mid, fmid
    return 0.5 * (lo + hi)


def newton_raphson(
    f: Callable[[float], float],
    x0: float,
    df: Callable[[float], float] | None = None,
    tol: float = 1e-10,
    max_iter: int = 100,
) -> float:
    """Find a root near x0 using Newton-Raphson (numeric derivative if df omitted)."""
    x = float(x0)
    h = 1e-6
    for _ in range(max_iter):
        fx = f(x)
        if abs(fx) < tol:
            return x
        dfx = df(x) if df is not None else (f(x + h) - f(x - h)) / (2 * h)
        if abs(dfx) < 1e-14:
            raise ValueError("Derivative near zero; Newton-Raphson did not converge.")
        x_next = x - fx / dfx
        if abs(x_next - x) < tol:
            return x_next
        x = x_next
    raise ValueError("Newton-Raphson exceeded maximum iterations.")
