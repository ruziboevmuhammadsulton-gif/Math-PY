"""Interactive Math Exam Prep Toolkit.

Includes step-by-step solvers (quadratic equations, 2x2 linear systems,
progressions, geometry) and an interactive practice quiz with explanations.
Zero external dependencies — uses only the Python standard library.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from typing import Callable, List, Tuple


# ── Solvers ──────────────────────────────────────────────────────────────


def solve_quadratic(a: float, b: float, c: float) -> Tuple[float, List[float]]:
    """Solve a*x^2 + b*x + c = 0. Returns (discriminant, real_roots)."""
    if a == 0:
        if b == 0:
            raise ValueError("Coefficients a and b cannot both be zero.")
        return 0.0, [-c / b]

    d = b * b - 4 * a * c
    if d < 0:
        return d, []
    if d == 0:
        return d, [-b / (2 * a)]
    sqrt_d = math.sqrt(d)
    r1 = (-b - sqrt_d) / (2 * a)
    r2 = (-b + sqrt_d) / (2 * a)
    return d, sorted([r1, r2])


def solve_linear_system_2x2(
    a1: float, b1: float, c1: float, a2: float, b2: float, c2: float
) -> Tuple[float, float]:
    """Solve:
        a1*x + b1*y = c1
        a2*x + b2*y = c2
    using Cramer's rule.
    """
    det = a1 * b2 - a2 * b1
    if det == 0:
        raise ValueError("No unique solution (determinant is 0).")
    x = (c1 * b2 - c2 * b1) / det
    y = (a1 * c2 - a2 * c1) / det
    return x, y


def arithmetic_progression(a1: float, d: float, n: int) -> Tuple[float, float]:
    """Return (nth_term, sum_of_n_terms) for an arithmetic progression."""
    if n < 1:
        raise ValueError("n must be >= 1.")
    an = a1 + (n - 1) * d
    sn = (n / 2) * (a1 + an)
    return an, sn


def geometric_progression(a1: float, r: float, n: int) -> Tuple[float, float]:
    """Return (nth_term, sum_of_n_terms) for a geometric progression."""
    if n < 1:
        raise ValueError("n must be >= 1.")
    an = a1 * (r ** (n - 1))
    if r == 1:
        sn = a1 * n
    else:
        sn = a1 * (1 - r**n) / (1 - r)
    return an, sn


def triangle_area_heron(a: float, b: float, c: float) -> float:
    """Compute triangle area using Heron's formula."""
    if a <= 0 or b <= 0 or c <= 0 or (a + b <= c) or (a + c <= b) or (b + c <= a):
        raise ValueError("Sides do not form a valid triangle.")
    s = (a + b + c) / 2
    return math.sqrt(s * (s - a) * (s - b) * (s - c))


# ── Practice Quiz Generator ──────────────────────────────────────────────


@dataclass
class Question:
    topic: str
    prompt: str
    answer: float
    explanation: str


def _gen_linear() -> Question:
    x = random.randint(-9, 12)
    a = random.choice([2, 3, 4, 5, 6, 7])
    b = random.randint(-15, 15)
    c = a * x + b
    sign = "+" if b >= 0 else "-"
    return Question(
        topic="Algebra",
        prompt=f"Solve for x: {a}x {sign} {abs(b)} = {c}",
        answer=float(x),
        explanation=f"{a}x = {c - b}  =>  x = {c - b} / {a} = {x}",
    )


def _gen_quadratic_sum() -> Question:
    r1 = random.randint(-6, 8)
    r2 = random.randint(-6, 8)
    b = -(r1 + r2)
    c = r1 * r2
    b_str = f"+ {b}x" if b >= 0 else f"- {abs(b)}x"
    c_str = f"+ {c}" if c >= 0 else f"- {abs(c)}"
    return Question(
        topic="Quadratics (Vieta's Formulas)",
        prompt=f"Find the SUM of the roots of: x^2 {b_str} {c_str} = 0",
        answer=float(r1 + r2),
        explanation=f"By Vieta's formulas, x1 + x2 = -b/a = {-b} (roots are {r1} and {r2}).",
    )


def _gen_percentage() -> Question:
    base = random.choice([50, 80, 120, 150, 200, 250, 400])
    pct = random.choice([10, 15, 20, 25, 30, 40])
    ans = base * pct / 100
    return Question(
        topic="Percentages",
        prompt=f"What is {pct}% of {base}?",
        answer=float(ans),
        explanation=f"{base} * ({pct} / 100) = {ans:g}",
    )


def _gen_geometry() -> Question:
    a, b, c = random.choice([(3, 4, 5), (5, 12, 13), (6, 8, 10), (8, 15, 17), (9, 12, 15)])
    return Question(
        topic="Geometry",
        prompt=f"A right triangle has legs {a} and {b}. What is its hypotenuse?",
        answer=float(c),
        explanation=f"c = sqrt({a}^2 + {b}^2) = sqrt({a*a + b*b}) = {c}",
    )


def _gen_progression() -> Question:
    a1 = random.randint(1, 10)
    d = random.randint(2, 7)
    n = random.randint(5, 12)
    an, _ = arithmetic_progression(a1, d, n)
    return Question(
        topic="Sequences",
        prompt=f"Arithmetic sequence starts at a1 = {a1} with common difference d = {d}. Find a_{n}.",
        answer=float(an),
        explanation=f"a_{n} = a1 + (n - 1)*d = {a1} + ({n} - 1)*{d} = {an:g}",
    )


GENERATORS: List[Callable[[], Question]] = [
    _gen_linear,
    _gen_quadratic_sum,
    _gen_percentage,
    _gen_geometry,
    _gen_progression,
]


def run_quiz(num_questions: int = 5) -> None:
    print(f"\n=== Math Practice Quiz ({num_questions} questions) ===")
    score = 0
    for i in range(1, num_questions + 1):
        q = random.choice(GENERATORS)()
        print(f"\nQ{i} [{q.topic}]: {q.prompt}")
        raw = input("Your answer: ").strip()
        try:
            user_val = float(raw)
        except ValueError:
            print(f"❌ Invalid number. Correct answer: {q.answer:g} ({q.explanation})")
            continue

        if math.isclose(user_val, q.answer, rel_tol=1e-4, abs_tol=1e-4):
            score += 1
            print(f"✅ Correct! ({q.explanation})")
        else:
            print(f"❌ Incorrect. Correct answer: {q.answer:g} ({q.explanation})")

    print(f"\nFinal Score: {score}/{num_questions} ({score / num_questions * 100:.0f}%)\n")


def run_quadratic_cli() -> None:
    print("\n--- Quadratic Equation Solver: ax^2 + bx + c = 0 ---")
    a = float(input("a = "))
    b = float(input("b = "))
    c = float(input("c = "))
    d, roots = solve_quadratic(a, b, c)
    print(f"Discriminant D = {d:g}")
    if not roots:
        print("No real roots (D < 0).")
    elif len(roots) == 1:
        print(f"One real root: x = {roots[0]:g}")
    else:
        print(f"Two real roots: x1 = {roots[0]:g}, x2 = {roots[1]:g}")


def main() -> None:
    while True:
        print("\n=== Math Prep Toolkit ===")
        print("1. Start Practice Quiz (5 questions)")
        print("2. Solve Quadratic Equation (ax^2 + bx + c = 0)")
        print("3. Solve 2x2 Linear System")
        print("4. Triangle Area (Heron's Formula)")
        print("0. Exit")
        choice = input("Select an option: ").strip()

        try:
            if choice == "1":
                run_quiz(5)
            elif choice == "2":
                run_quadratic_cli()
            elif choice == "3":
                print("\n--- 2x2 System: a1*x + b1*y = c1, a2*x + b2*y = c2 ---")
                vals = [float(input(f"{name} = ")) for name in ("a1", "b1", "c1", "a2", "b2", "c2")]
                x, y = solve_linear_system_2x2(*vals)
                print(f"Solution: x = {x:g}, y = {y:g}")
            elif choice == "4":
                a, b, c = (float(input(f"Side {s} = ")) for s in ("a", "b", "c"))
                print(f"Area = {triangle_area_heron(a, b, c):.4f}")
            elif choice == "0":
                print("Good luck with your math prep!")
                break
            else:
                print("Please choose 0-4.")
        except ValueError as exc:
            print(f"Error: {exc}")


if __name__ == "__main__":
    main()
