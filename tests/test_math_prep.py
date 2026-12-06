"""Comprehensive unit test suite for Math-PY (Grades 1-11 + University Math)."""

from __future__ import annotations

import math
import unittest
from fractions import Fraction

from math_py import (
    arithmetic_progression,
    binomial_pmf,
    bisection_root,
    circle_properties,
    cone_properties,
    cross_product,
    cylinder_properties,
    derivative,
    descriptive_stats,
    determinant,
    dot_product,
    eigenvalues_2x2,
    fraction_operate,
    gcd_lcm,
    geometric_progression,
    integrate_simpson,
    integrate_trapezoid,
    law_of_cosines_side,
    linear_regression,
    matrix_inverse,
    matrix_multiply,
    newton_raphson,
    normal_cdf,
    percentage_change,
    prime_factorization,
    regular_polygon_area,
    second_derivative,
    solve_linear_system,
    solve_ode_rk4,
    solve_quadratic,
    sphere_properties,
    transpose,
    triangle_properties,
)
from math_py.quiz_engine import GRADE_GENERATORS, generate_exam


class TestGrades1To6(unittest.TestCase):
    def test_number_theory_and_fractions(self) -> None:
        self.assertEqual(prime_factorization(360), [2, 2, 2, 3, 3, 5])
        self.assertEqual(gcd_lcm(18, 24), (6, 72))
        self.assertEqual(fraction_operate("3/4", "+", "5/6"), Fraction(19, 12))
        self.assertEqual(fraction_operate("2/3", "/", "4/9"), Fraction(3, 2))
        self.assertAlmostEqual(percentage_change(80, 100), 25.0)


class TestGeometryAndTrig(unittest.TestCase):
    def test_2d_and_3d_geometry(self) -> None:
        tri = triangle_properties(3, 4, 5)
        self.assertAlmostEqual(tri["area"], 6.0)
        self.assertAlmostEqual(tri["angle_C_deg"], 90.0)
        self.assertAlmostEqual(circle_properties(2)["area"], 4 * math.pi)
        self.assertAlmostEqual(regular_polygon_area(4, 5), 25.0)
        self.assertAlmostEqual(sphere_properties(3)["volume"], 36 * math.pi)
        self.assertAlmostEqual(cylinder_properties(2, 5)["volume"], 20 * math.pi)
        self.assertAlmostEqual(cone_properties(3, 4)["slant_height"], 5.0)
        self.assertAlmostEqual(law_of_cosines_side(3, 4, 90), 5.0)


class TestAlgebraAndSolvers(unittest.TestCase):
    def test_quadratics_real_and_complex(self) -> None:
        d, roots = solve_quadratic(1, -5, 6)
        self.assertEqual(d, 1)
        self.assertEqual(roots, [2.0, 3.0])

        d2, croots = solve_quadratic(1, 0, 4)
        self.assertEqual(d2, -16)
        self.assertEqual(croots, [-2j, 2j])

    def test_linear_system_3x3(self) -> None:
        a = [[2, 1, -1], [-3, -1, 2], [-2, 1, 2]]
        b = [8, -11, -3]
        sol = solve_linear_system(a, b)
        for got, exp in zip(sol, [2.0, 3.0, -1.0]):
            self.assertAlmostEqual(got, exp, places=6)

    def test_progressions_and_roots(self) -> None:
        self.assertEqual(arithmetic_progression(2, 3, 5), (14.0, 40.0))
        self.assertEqual(geometric_progression(2, 3, 4), (54.0, 80.0))
        self.assertAlmostEqual(bisection_root(lambda x: x * x - 2, 1, 2), math.sqrt(2), places=7)
        self.assertAlmostEqual(newton_raphson(lambda x: x * x - 9, 2.0), 3.0, places=7)


class TestCalculusAndLinearAlgebra(unittest.TestCase):
    def test_calculus(self) -> None:
        self.assertAlmostEqual(derivative(lambda x: x**3, 2.0), 12.0, places=5)
        self.assertAlmostEqual(second_derivative(lambda x: x**3, 2.0), 12.0, places=3)
        self.assertAlmostEqual(integrate_trapezoid(lambda x: x**2, 0, 3, 2000), 9.0, places=4)
        self.assertAlmostEqual(integrate_simpson(math.sin, 0, math.pi, 200), 2.0, places=6)
        # dy/dx = y, y(0) = 1 => y(1) = e
        traj = solve_ode_rk4(lambda x, y: y, 0.0, 1.0, 1.0, steps=100)
        self.assertAlmostEqual(traj[-1][1], math.e, places=6)

    def test_linear_algebra(self) -> None:
        m = [[4, 7], [2, 6]]
        self.assertAlmostEqual(determinant(m), 10.0)
        inv = matrix_inverse(m)
        ident = matrix_multiply(m, inv)
        self.assertAlmostEqual(ident[0][0], 1.0)
        self.assertAlmostEqual(ident[0][1], 0.0)
        self.assertEqual(transpose([[1, 2, 3], [4, 5, 6]]), [[1, 4], [2, 5], [3, 6]])
        self.assertEqual(dot_product([1, 2, 3], [4, 5, 6]), 32.0)
        self.assertEqual(cross_product([1, 0, 0], [0, 1, 0]), [0, 0, 1])
        self.assertEqual(eigenvalues_2x2([[2, 0], [0, 5]]), (2.0, 5.0))


class TestStatisticsAndQuiz(unittest.TestCase):
    def test_statistics(self) -> None:
        s = descriptive_stats([2, 4, 4, 4, 5, 5, 7, 9], sample=False)
        self.assertAlmostEqual(s.mean, 5.0)
        self.assertAlmostEqual(s.std_dev, 2.0)
        reg = linear_regression([1, 2, 3, 4], [3, 5, 7, 9])
        self.assertAlmostEqual(reg.slope, 2.0)
        self.assertAlmostEqual(reg.intercept, 1.0)
        self.assertAlmostEqual(reg.r_squared, 1.0)
        self.assertAlmostEqual(normal_cdf(0.0), 0.5)
        self.assertAlmostEqual(binomial_pmf(4, 2, 0.5), 0.375)

    def test_all_grade_quiz_generators(self) -> None:
        for band in GRADE_GENERATORS:
            qs = generate_exam(num_questions=5, grade_band=band)
            self.assertEqual(len(qs), 5)
            for q in qs:
                self.assertTrue(q.prompt)
                self.assertTrue(math.isfinite(q.answer))


if __name__ == "__main__":
    unittest.main()
