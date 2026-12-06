"""Elementary arithmetic, number theory, 2D/3D geometry, and trigonometry (Grades 1-11)."""

from __future__ import annotations

import math
from fractions import Fraction
from typing import Dict, List, Tuple


# ── Grades 1-6: Number Theory & Fractions ────────────────────────────────


def prime_factorization(n: int) -> List[int]:
    """Return prime factors of integer n >= 2 in ascending order."""
    if n < 2:
        raise ValueError("n must be an integer >= 2.")
    factors: List[int] = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        factors.append(n)
    return factors


def gcd_lcm(a: int, b: int) -> Tuple[int, int]:
    """Return (GCD, LCM) for two non-zero integers."""
    if a == 0 and b == 0:
        raise ValueError("Both numbers cannot be zero.")
    g = math.gcd(a, b)
    lcm = abs(a * b) // g if g else 0
    return g, lcm


def fraction_operate(a: str, op: str, b: str) -> Fraction:
    """Exact fraction arithmetic: op in {'+', '-', '*', '/'}."""
    f1, f2 = Fraction(a), Fraction(b)
    if op == "+":
        return f1 + f2
    if op == "-":
        return f1 - f2
    if op == "*":
        return f1 * f2
    if op == "/":
        if f2 == 0:
            raise ValueError("Division by zero.")
        return f1 / f2
    raise ValueError(f"Unsupported operator: {op}")


def percentage_change(old_val: float, new_val: float) -> float:
    if old_val == 0:
        raise ValueError("Initial value cannot be zero.")
    return ((new_val - old_val) / old_val) * 100.0


# ── Grades 5-10: 2D Plane Geometry ───────────────────────────────────────


def triangle_properties(a: float, b: float, c: float) -> Dict[str, float]:
    """Perimeter, area (Heron), inradius, circumradius, and angles (deg) of a triangle."""
    if a <= 0 or b <= 0 or c <= 0 or (a + b <= c) or (a + c <= b) or (b + c <= a):
        raise ValueError("Sides do not form a valid triangle.")
    p = a + b + c
    s = p / 2.0
    area = math.sqrt(s * (s - a) * (s - b) * (s - c))
    inradius = area / s
    circumradius = (a * b * c) / (4.0 * area)
    angle_a = math.degrees(math.acos(max(-1.0, min(1.0, (b * b + c * c - a * a) / (2 * b * c)))))
    angle_b = math.degrees(math.acos(max(-1.0, min(1.0, (a * a + c * c - b * b) / (2 * a * c)))))
    angle_c = 180.0 - angle_a - angle_b
    return {
        "perimeter": p,
        "area": area,
        "inradius": inradius,
        "circumradius": circumradius,
        "angle_A_deg": angle_a,
        "angle_B_deg": angle_b,
        "angle_C_deg": angle_c,
    }


def circle_properties(radius: float) -> Dict[str, float]:
    if radius <= 0:
        raise ValueError("Radius must be > 0.")
    return {
        "diameter": 2.0 * radius,
        "circumference": 2.0 * math.pi * radius,
        "area": math.pi * radius * radius,
    }


def regular_polygon_area(n_sides: int, side_length: float) -> float:
    if n_sides < 3 or side_length <= 0:
        raise ValueError("Require n_sides >= 3 and side_length > 0.")
    return (n_sides * side_length * side_length) / (4.0 * math.tan(math.pi / n_sides))


# ── Grades 9-11: 3D Stereometry (Solid Geometry) ─────────────────────────


def sphere_properties(radius: float) -> Dict[str, float]:
    if radius <= 0:
        raise ValueError("Radius must be > 0.")
    return {
        "surface_area": 4.0 * math.pi * radius**2,
        "volume": (4.0 / 3.0) * math.pi * radius**3,
    }


def cylinder_properties(radius: float, height: float) -> Dict[str, float]:
    if radius <= 0 or height <= 0:
        raise ValueError("Radius and height must be > 0.")
    lateral = 2.0 * math.pi * radius * height
    total = lateral + 2.0 * math.pi * radius**2
    volume = math.pi * radius**2 * height
    return {"lateral_area": lateral, "total_surface_area": total, "volume": volume}


def cone_properties(radius: float, height: float) -> Dict[str, float]:
    if radius <= 0 or height <= 0:
        raise ValueError("Radius and height must be > 0.")
    slant = math.hypot(radius, height)
    lateral = math.pi * radius * slant
    total = lateral + math.pi * radius**2
    volume = (1.0 / 3.0) * math.pi * radius**2 * height
    return {
        "slant_height": slant,
        "lateral_area": lateral,
        "total_surface_area": total,
        "volume": volume,
    }


def law_of_cosines_side(a: float, b: float, gamma_deg: float) -> float:
    """Compute third side c given two sides a, b and included angle gamma (degrees)."""
    if a <= 0 or b <= 0 or not (0.0 < gamma_deg < 180.0):
        raise ValueError("Require positive sides and 0 < gamma_deg < 180.")
    return math.sqrt(a * a + b * b - 2.0 * a * b * math.cos(math.radians(gamma_deg)))
