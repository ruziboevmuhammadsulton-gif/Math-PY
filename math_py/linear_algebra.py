"""Linear algebra operations: matrices, determinants, inverses, vectors, eigenvalues."""

from __future__ import annotations

import cmath
import math
from typing import List, Sequence, Tuple, Union

Matrix = List[List[float]]
Number = Union[float, complex]


def transpose(a: Sequence[Sequence[float]]) -> Matrix:
    if not a:
        return []
    return [[float(a[r][c]) for r in range(len(a))] for c in range(len(a[0]))]


def matrix_multiply(a: Sequence[Sequence[float]], b: Sequence[Sequence[float]]) -> Matrix:
    if not a or not b or len(a[0]) != len(b):
        raise ValueError("Incompatible matrix dimensions for multiplication.")
    rows, inner, cols = len(a), len(b), len(b[0])
    return [
        [sum(float(a[i][k]) * float(b[k][j]) for k in range(inner)) for j in range(cols)]
        for i in range(rows)
    ]


def determinant(a: Sequence[Sequence[float]]) -> float:
    """Compute determinant of an n x n matrix via Gaussian elimination."""
    n = len(a)
    if n == 0 or any(len(row) != n for row in a):
        raise ValueError("Matrix must be non-empty and square.")
    m = [list(map(float, row)) for row in a]
    det = 1.0
    for col in range(n):
        pivot_row = max(range(col, n), key=lambda r: abs(m[r][col]))
        if abs(m[pivot_row][col]) < 1e-12:
            return 0.0
        if pivot_row != col:
            m[col], m[pivot_row] = m[pivot_row], m[col]
            det = -det
        pivot = m[col][col]
        det *= pivot
        for r in range(col + 1, n):
            factor = m[r][col] / pivot
            for c in range(col, n):
                m[r][c] -= factor * m[col][c]
    return det


def matrix_inverse(a: Sequence[Sequence[float]]) -> Matrix:
    """Compute the inverse of an invertible n x n matrix via Gauss-Jordan elimination."""
    n = len(a)
    if n == 0 or any(len(row) != n for row in a):
        raise ValueError("Matrix must be non-empty and square.")
    aug = [
        list(map(float, a[i])) + [1.0 if i == j else 0.0 for j in range(n)]
        for i in range(n)
    ]
    for col in range(n):
        pivot_row = max(range(col, n), key=lambda r: abs(aug[r][col]))
        if abs(aug[pivot_row][col]) < 1e-12:
            raise ValueError("Matrix is singular and cannot be inverted.")
        aug[col], aug[pivot_row] = aug[pivot_row], aug[col]
        pivot = aug[col][col]
        for j in range(2 * n):
            aug[col][j] /= pivot
        for r in range(n):
            if r != col:
                factor = aug[r][col]
                for j in range(2 * n):
                    aug[r][j] -= factor * aug[col][j]
    return [row[n:] for row in aug]


def dot_product(u: Sequence[float], v: Sequence[float]) -> float:
    if len(u) != len(v):
        raise ValueError("Vectors must have the same length.")
    return sum(float(x) * float(y) for x, y in zip(u, v))


def cross_product(u: Sequence[float], v: Sequence[float]) -> List[float]:
    if len(u) != 3 or len(v) != 3:
        raise ValueError("Cross product requires 3D vectors.")
    return [
        u[1] * v[2] - u[2] * v[1],
        u[2] * v[0] - u[0] * v[2],
        u[0] * v[1] - u[1] * v[0],
    ]


def eigenvalues_2x2(a: Sequence[Sequence[float]]) -> Tuple[Number, Number]:
    """Compute exact eigenvalues of a 2x2 matrix."""
    if len(a) != 2 or len(a[0]) != 2 or len(a[1]) != 2:
        raise ValueError("Expected a 2x2 matrix.")
    tr = a[0][0] + a[1][1]
    det = a[0][0] * a[1][1] - a[0][1] * a[1][0]
    disc = tr * tr - 4 * det
    if disc >= 0:
        s = math.sqrt(disc)
        return ((tr - s) / 2.0, (tr + s) / 2.0)
    s = cmath.sqrt(disc)
    return ((tr - s) / 2.0, (tr + s) / 2.0)
