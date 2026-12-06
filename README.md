# Math-PY — Complete Grade 1–11 & University Mathematics Platform

![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-2ea44f)
![Curriculum](https://img.shields.io/badge/Curriculum-Grades%201%E2%80%9311%20%2B%20Calculus-818cf8)
![Tests](https://img.shields.io/badge/Unit%20Tests-Passing-brightgreen)

**Math-PY** is a full-spectrum mathematics learning platform, formula encyclopedia, numerical solver library, and interactive web application covering the entire school curriculum from **Grade 1 through Grade 11** plus **University Engineering Math** (Calculus, ODEs, Linear Algebra, and Statistics).

### 🚀 Live Interactive Web App
👉 **[Open Math-PY Web Platform (GitHub Pages)](https://ruziboevmuhammadsulton-gif.github.io/Math-PY/)**
- **Formula Explorer** — Searchable Grade 1–11+ formula library with explanations & examples
- **Function & Calculus Grapher** — Live HTML5 Canvas plotter for $f(x)$, $f'(x)$, and shaded definite integrals $\int_a^b f(x)\,dx$
- **Step-by-Step Calculators** — Number theory, quadratics (real & complex), linear systems, 2D/3D geometry, progressions, statistics & combinatorics
- **Adaptive Practice Quiz** — Randomized exam simulator filtered by grade level with instant step-by-step explanations

---

## Complete Grade 1–11+ Curriculum Coverage

| Grade Band | Topics Covered | Guide | Python Module |
| --- | --- | --- | --- |
| **Grades 1–4** | Arithmetic laws, order of operations, division with remainder, motion/work problems, measurement units, basic area & perimeter | [`grades_1_4_elementary.md`](./curriculum/grades_1_4_elementary.md) | `math_py/quiz_engine.py` |
| **Grades 5–6** | Divisibility rules, prime factorization, GCD/LCM, exact fraction arithmetic, ratios, proportions, percentages, circles, prisms | [`grades_5_6_prealgebra.md`](./curriculum/grades_5_6_prealgebra.md) | `math_py/geometry_school.py` |
| **Grades 7–8** | Polynomial identities, exponents & radicals, linear functions & systems, quadratics (discriminant, Vieta, vertex), planimetry & Pythagoras | [`grades_7_8_algebra_geometry.md`](./curriculum/grades_7_8_algebra_geometry.md) | `math_py/algebra.py` |
| **Grades 9–10** | Arithmetic & geometric progressions, full trigonometry (identities, Law of Sines/Cosines), logarithms, vectors, 3D stereometry (cylinder, cone, sphere) | [`grades_9_10_advanced.md`](./curriculum/grades_9_10_advanced.md) | `math_py/geometry_school.py` |
| **Grade 11 & University** | Limits, derivatives, integrals (Simpson/Trapezoid), ODEs (Runge-Kutta RK4), complex numbers, combinatorics, probability, linear regression, matrices & eigenvalues | [`grade_11_calculus_prob.md`](./curriculum/grade_11_calculus_prob.md) | `math_py/calculus.py`, `linear_algebra.py`, `statistics.py` |

📘 **Quick Master Reference:** [`formulas_cheatsheet.md`](./formulas_cheatsheet.md) (100+ essential formulas rendered in LaTeX).

---

## Architecture

```mermaid
flowchart LR
    A[index.html Web App] --> B[Grade 1-11 Formula Explorer]
    A --> C[Canvas Function & Calculus Grapher]
    A --> D[Interactive Solvers & Quiz]
    E[math_prep.py CLI] --> F[math_py Package]
    F --> G[geometry_school.py<br/>Grades 1-10]
    F --> H[algebra.py<br/>Systems, Quadratics, Roots]
    F --> I[calculus.py<br/>Derivatives, Simpson, RK4]
    F --> J[linear_algebra.py<br/>Matrices, Det, Inverse, Eigen]
    F --> K[statistics.py<br/>Stats, Regression, Distributions]
    F --> L[quiz_engine.py<br/>Grade 1-11 Exam Engine]
```

---

## Python Library Usage

Zero external dependencies — uses only the Python 3.9+ standard library:

```python
import math
from math_py import (
    prime_factorization,
    solve_quadratic,
    solve_linear_system,
    integrate_simpson,
    solve_ode_rk4,
    matrix_inverse,
    linear_regression,
)

# Grades 5-6: Prime Factorization
print(prime_factorization(360))  # [2, 2, 2, 3, 3, 5]

# Grades 8-11: Quadratic Equation (Real & Complex)
print(solve_quadratic(1, 0, 4))  # (-16, [-2j, 2j])

# Grade 11+: Definite Integral via Simpson's Rule
print(integrate_simpson(math.sin, 0, math.pi))  # 2.0

# University: 4th-Order Runge-Kutta ODE Solver (dy/dx = y, y(0) = 1 -> y(1) = e)
trajectory = solve_ode_rk4(lambda x, y: y, x0=0.0, y0=1.0, x_end=1.0, steps=100)
print(trajectory[-1][1])  # 2.7182818...

# Statistics: Ordinary Least Squares Linear Regression
reg = linear_regression([1, 2, 3, 4], [3, 5, 7, 9])
print(reg.slope, reg.intercept, reg.r_squared)  # 2.0 1.0 1.0
```

## Running Locally

```bash
# Interactive CLI (Quizzes + Calculators for Grades 1–11+)
python math_prep.py

# Run full automated test suite
python -m unittest discover -s tests -v
```

---

## Author

**Muhammadsulton Ro‘ziboyev** — Mechanical Engineering Student at Turin Polytechnic University in Tashkent (TTPU) | Head of Sport Department, TTPU Student Union
