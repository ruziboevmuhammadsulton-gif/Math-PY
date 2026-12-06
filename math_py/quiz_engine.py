"""Grade 1-11 + University adaptive math exam practice engine."""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from typing import Callable, Dict, List

from math_py.algebra import arithmetic_progression


@dataclass
class Question:
    grade_band: str
    topic: str
    prompt: str
    answer: float
    explanation: str


# ── Grades 1-4: Elementary Arithmetic & Basic Geometry ───────────────────


def _q_g1_4_ops() -> Question:
    a, b, c = random.randint(12, 48), random.randint(3, 9), random.randint(4, 12)
    ans = a + b * c
    return Question(
        grade_band="Grades 1-4",
        topic="Order of Operations",
        prompt=f"Calculate: {a} + {b} × {c}",
        answer=float(ans),
        explanation=f"Multiply first: {b} × {c} = {b*c}, then {a} + {b*c} = {ans}.",
    )


def _q_g1_4_rect() -> Question:
    w, h = random.randint(4, 15), random.randint(3, 12)
    return Question(
        grade_band="Grades 1-4",
        topic="Rectangle Area",
        prompt=f"A rectangle has length {w} cm and width {h} cm. Find its area (cm²).",
        answer=float(w * h),
        explanation=f"Area = length × width = {w} × {h} = {w*h} cm².",
    )


# ── Grades 5-6: Fractions, Ratios, GCD/LCM, Percentages ──────────────────


def _q_g5_6_gcd() -> Question:
    k = random.choice([3, 4, 5, 6, 8, 9, 12])
    m, n = random.choice([(2, 3), (3, 5), (2, 5), (3, 4), (4, 5)])
    a, b = k * m, k * n
    ans = math.gcd(a, b)
    return Question(
        grade_band="Grades 5-6",
        topic="Number Theory (GCD)",
        prompt=f"Find the Greatest Common Divisor: GCD({a}, {b})",
        answer=float(ans),
        explanation=f"Both {a} and {b} share the largest common factor {ans}.",
    )


def _q_g5_6_percent() -> Question:
    base = random.choice([60, 80, 120, 150, 200, 250, 400])
    pct = random.choice([10, 15, 20, 25, 30, 40, 75])
    ans = base * pct / 100.0
    return Question(
        grade_band="Grades 5-6",
        topic="Percentages",
        prompt=f"What is {pct}% of {base}?",
        answer=float(ans),
        explanation=f"{base} × ({pct}/100) = {ans:g}.",
    )


# ── Grades 7-8: Algebra, Linear Equations, Quadratics, Pythagoras ────────


def _q_g7_8_linear() -> Question:
    x = random.randint(-9, 12)
    a = random.choice([2, 3, 4, 5, 6, 7])
    b = random.randint(-15, 15)
    c = a * x + b
    sign = "+" if b >= 0 else "-"
    return Question(
        grade_band="Grades 7-8",
        topic="Linear Equations",
        prompt=f"Solve for x: {a}x {sign} {abs(b)} = {c}",
        answer=float(x),
        explanation=f"{a}x = {c - b}  =>  x = {x}.",
    )


def _q_g7_8_vieta() -> Question:
    r1, r2 = random.randint(-7, 9), random.randint(-7, 9)
    b, c = -(r1 + r2), r1 * r2
    b_str = f"+ {b}x" if b >= 0 else f"- {abs(b)}x"
    c_str = f"+ {c}" if c >= 0 else f"- {abs(c)}"
    return Question(
        grade_band="Grades 7-8",
        topic="Quadratics (Vieta)",
        prompt=f"Find the SUM of the roots of x² {b_str} {c_str} = 0",
        answer=float(r1 + r2),
        explanation=f"By Vieta's formula: x1 + x2 = -b/a = {-b} (roots: {r1}, {r2}).",
    )


def _q_g7_8_pythagoras() -> Question:
    a, b, c = random.choice([(3, 4, 5), (5, 12, 13), (6, 8, 10), (8, 15, 17), (9, 12, 15)])
    return Question(
        grade_band="Grades 7-8",
        topic="Pythagorean Theorem",
        prompt=f"A right triangle has legs {a} and {b}. Find the hypotenuse.",
        answer=float(c),
        explanation=f"c = sqrt({a}² + {b}²) = sqrt({a*a + b*b}) = {c}.",
    )


# ── Grades 9-10: Progressions, Logarithms, Trigonometry, Stereometry ─────


def _q_g9_10_progression() -> Question:
    a1, d, n = random.randint(1, 10), random.randint(2, 7), random.randint(5, 14)
    an, _ = arithmetic_progression(a1, d, n)
    return Question(
        grade_band="Grades 9-10",
        topic="Arithmetic Progression",
        prompt=f"Arithmetic sequence: a₁ = {a1}, d = {d}. Find a_{n}.",
        answer=float(an),
        explanation=f"a_{n} = {a1} + ({n}-1)×{d} = {an:g}.",
    )


def _q_g9_10_log() -> Question:
    base = random.choice([2, 3, 5, 10])
    exp = random.randint(2, 4)
    val = base**exp
    return Question(
        grade_band="Grades 9-10",
        topic="Logarithms",
        prompt=f"Evaluate: log_{base}({val})",
        answer=float(exp),
        explanation=f"Because {base}^{exp} = {val}, log_{base}({val}) = {exp}.",
    )


# ── Grade 11 & University: Calculus, Linear Algebra, Combinatorics ───────


def _q_g11_derivative() -> Question:
    a = random.randint(1, 6)
    b = random.randint(-8, 8)
    x0 = random.randint(-3, 5)
    ans = 3 * a * (x0**2) + b
    b_str = f"+ {b}x" if b >= 0 else f"- {abs(b)}x"
    return Question(
        grade_band="Grade 11+",
        topic="Calculus (Derivative)",
        prompt=f"If f(x) = {a}x³ {b_str} + 4, find f'({x0}).",
        answer=float(ans),
        explanation=f"f'(x) = {3*a}x² {b:+d}  =>  f'({x0}) = {ans}.",
    )


def _q_g11_integral() -> Question:
    a = random.choice([2, 4, 6])
    upper = random.randint(1, 5)
    ans = (a / 2.0) * (upper**2)
    return Question(
        grade_band="Grade 11+",
        topic="Calculus (Integral)",
        prompt=f"Evaluate ∫ from 0 to {upper} of ({a}x) dx",
        answer=float(ans),
        explanation=f"Antiderivative is {a//2}x². Evaluated at {upper}: {ans:g}.",
    )


def _q_g11_det() -> Question:
    a, b = random.randint(-5, 6), random.randint(-5, 6)
    c, d = random.randint(-5, 6), random.randint(-5, 6)
    det = a * d - b * c
    return Question(
        grade_band="Grade 11+",
        topic="Linear Algebra",
        prompt=f"Compute det([[{a}, {b}], [{c}, {d}]])",
        answer=float(det),
        explanation=f"det = ({a})({d}) - ({b})({c}) = {det}.",
    )


def _q_g11_comb() -> Question:
    n = random.randint(5, 8)
    k = random.randint(2, 3)
    ans = math.comb(n, k)
    return Question(
        grade_band="Grade 11+",
        topic="Combinatorics",
        prompt=f"Compute the number of combinations C({n}, {k}).",
        answer=float(ans),
        explanation=f"C({n},{k}) = {n}! / ({k}!({n-k})!) = {ans}.",
    )


GRADE_GENERATORS: Dict[str, List[Callable[[], Question]]] = {
    "1-4": [_q_g1_4_ops, _q_g1_4_rect],
    "5-6": [_q_g5_6_gcd, _q_g5_6_percent],
    "7-8": [_q_g7_8_linear, _q_g7_8_vieta, _q_g7_8_pythagoras],
    "9-10": [_q_g9_10_progression, _q_g9_10_log],
    "11+": [_q_g11_derivative, _q_g11_integral, _q_g11_det, _q_g11_comb],
}


def generate_exam(num_questions: int = 8, grade_band: str = "all") -> List[Question]:
    if grade_band != "all" and grade_band in GRADE_GENERATORS:
        pool = GRADE_GENERATORS[grade_band]
    else:
        pool = [fn for funcs in GRADE_GENERATORS.values() for fn in funcs]
    return [random.choice(pool)() for _ in range(num_questions)]
