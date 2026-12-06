"""Math-PY Interactive CLI Entrypoint (Grades 1-11 + University Math)."""

from __future__ import annotations

import math

from math_py import (
    cone_properties,
    cylinder_properties,
    descriptive_stats,
    determinant,
    fraction_operate,
    gcd_lcm,
    integrate_simpson,
    prime_factorization,
    solve_linear_system,
    solve_quadratic,
    sphere_properties,
    triangle_properties,
)
from math_py.quiz_engine import generate_exam


def run_quiz() -> None:
    print("\nChoose grade level: all | 1-4 | 5-6 | 7-8 | 9-10 | 11+")
    band = input("Grade band [all]: ").strip() or "all"
    count_raw = input("Number of questions [6]: ").strip()
    count = int(count_raw) if count_raw.isdigit() else 6

    questions = generate_exam(num_questions=count, grade_band=band)
    score = 0
    for idx, q in enumerate(questions, 1):
        print(f"\nQ{idx} [{q.grade_band} · {q.topic}]: {q.prompt}")
        raw = input("Your answer: ").strip()
        try:
            ans = float(raw)
        except ValueError:
            print(f"❌ Invalid number. Answer: {q.answer:g} ({q.explanation})")
            continue
        if math.isclose(ans, q.answer, rel_tol=1e-3, abs_tol=1e-3):
            score += 1
            print(f"✅ Correct! ({q.explanation})")
        else:
            print(f"❌ Incorrect. Answer: {q.answer:g} ({q.explanation})")
    print(f"\nFinal Score: {score}/{len(questions)} ({score / len(questions) * 100:.0f}%)\n")


def main() -> None:
    while True:
        print("\n=== Math-PY: Grade 1–11 + University Toolkit ===")
        print("1. Interactive Exam Quiz (Grades 1–11+)")
        print("2. Number Theory (Prime Factors, GCD & LCM) [Grades 5–6]")
        print("3. Exact Fraction Calculator [Grades 5–6]")
        print("4. Quadratic Equation Solver (Real & Complex) [Grades 8–11]")
        print("5. 2x2 Linear System & Determinant [Grades 7–11]")
        print("6. 2D Triangle & 3D Solid Geometry (Sphere/Cylinder/Cone) [Grades 6–11]")
        print("7. Statistics Summary (Mean, Median, Std Dev) [Grades 9–11]")
        print("8. Definite Integral of Polynomial (Simpson's Rule) [Grade 11+]")
        print("0. Exit")

        choice = input("Select option: ").strip()
        try:
            if choice == "1":
                run_quiz()
            elif choice == "2":
                a = int(input("First integer a = "))
                b = int(input("Second integer b = "))
                g, lcm = gcd_lcm(a, b)
                print(f"GCD({a}, {b}) = {g}, LCM({a}, {b}) = {lcm}")
                if a >= 2:
                    print(f"Prime factors of {a}: {prime_factorization(a)}")
            elif choice == "3":
                f1 = input("First fraction (e.g. 3/4): ").strip()
                op = input("Operator (+, -, *, /): ").strip()
                f2 = input("Second fraction (e.g. 5/6): ").strip()
                res = fraction_operate(f1, op, f2)
                print(f"Exact result: {res} (≈ {float(res):.6g})")
            elif choice == "4":
                a, b, c = float(input("a = ")), float(input("b = ")), float(input("c = "))
                d, roots = solve_quadratic(a, b, c)
                print(f"Discriminant D = {d:g} | Roots = {roots}")
            elif choice == "5":
                print("System: a1*x + b1*y = c1, a2*x + b2*y = c2")
                a1, b1, c1 = float(input("a1 = ")), float(input("b1 = ")), float(input("c1 = "))
                a2, b2, c2 = float(input("a2 = ")), float(input("b2 = ")), float(input("c2 = "))
                mat = [[a1, b1], [a2, b2]]
                print(f"det(A) = {determinant(mat):g}")
                x, y = solve_linear_system(mat, [c1, c2])
                print(f"Solution: x = {x:g}, y = {y:g}")
            elif choice == "6":
                shape = input("Shape (triangle / sphere / cylinder / cone): ").strip().lower()
                if shape == "triangle":
                    a, b, c = float(input("a = ")), float(input("b = ")), float(input("c = "))
                    print(triangle_properties(a, b, c))
                elif shape == "sphere":
                    print(sphere_properties(float(input("radius = "))))
                elif shape == "cylinder":
                    print(cylinder_properties(float(input("radius = ")), float(input("height = "))))
                elif shape == "cone":
                    print(cone_properties(float(input("radius = ")), float(input("height = "))))
            elif choice == "7":
                nums = [float(x) for x in input("Enter numbers separated by spaces: ").split()]
                print(descriptive_stats(nums))
            elif choice == "8":
                print("Integrate a*x^2 + b*x + c from lo to hi:")
                a, b, c = float(input("a = ")), float(input("b = ")), float(input("c = "))
                lo, hi = float(input("lo = ")), float(input("hi = "))
                val = integrate_simpson(lambda x: a * x * x + b * x + c, lo, hi)
                print(f"Integral ≈ {val:.6f}")
            elif choice == "0":
                print("Good luck studying!")
                break
        except ValueError as exc:
            print(f"Error: {exc}")


if __name__ == "__main__":
    main()
