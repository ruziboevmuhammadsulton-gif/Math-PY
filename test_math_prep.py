"""Unit tests for math_prep solvers and quiz generators."""

from __future__ import annotations

import math
import unittest

from math_prep import (
    GENERATORS,
    arithmetic_progression,
    geometric_progression,
    solve_linear_system_2x2,
    solve_quadratic,
    triangle_area_heron,
)


class TestMathPrep(unittest.TestCase):
    def test_quadratic_two_roots(self) -> None:
        d, roots = solve_quadratic(1, -5, 6)
        self.assertEqual(d, 1)
        self.assertEqual(roots, [2.0, 3.0])

    def test_quadratic_no_real_roots(self) -> None:
        d, roots = solve_quadratic(1, 0, 4)
        self.assertEqual(d, -16)
        self.assertEqual(roots, [])

    def test_linear_system(self) -> None:
        # 2x + y = 5, x - y = 1 => x = 2, y = 1
        x, y = solve_linear_system_2x2(2, 1, 5, 1, -1, 1)
        self.assertAlmostEqual(x, 2.0)
        self.assertAlmostEqual(y, 1.0)

    def test_progressions(self) -> None:
        an, sn = arithmetic_progression(2, 3, 5)
        self.assertEqual((an, sn), (14, 40))
        gn, gsum = geometric_progression(2, 3, 4)
        self.assertEqual((gn, gsum), (54, 80))

    def test_heron_area(self) -> None:
        self.assertAlmostEqual(triangle_area_heron(3, 4, 5), 6.0)
        with self.assertRaises(ValueError):
            triangle_area_heron(1, 2, 10)

    def test_quiz_generators(self) -> None:
        for gen in GENERATORS:
            q = gen()
            self.assertTrue(q.prompt)
            self.assertTrue(math.isfinite(q.answer))


if __name__ == "__main__":
    unittest.main()
