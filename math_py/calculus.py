"""Numerical calculus: differentiation, definite integration, and ODE solvers."""

from __future__ import annotations

from typing import Callable, List, Tuple


def derivative(f: Callable[[float], float], x: float, h: float = 1e-6) -> float:
    """First derivative f'(x) via 2nd-order central difference."""
    return (f(x + h) - f(x - h)) / (2.0 * h)


def second_derivative(f: Callable[[float], float], x: float, h: float = 1e-4) -> float:
    """Second derivative f''(x) via central difference."""
    return (f(x + h) - 2.0 * f(x) + f(x - h)) / (h * h)


def integrate_trapezoid(
    f: Callable[[float], float], a: float, b: float, steps: int = 1000
) -> float:
    """Definite integral of f(x) from a to b using the composite trapezoidal rule."""
    if steps < 1:
        raise ValueError("steps must be >= 1.")
    h = (b - a) / steps
    total = 0.5 * (f(a) + f(b))
    for i in range(1, steps):
        total += f(a + i * h)
    return total * h


def integrate_simpson(
    f: Callable[[float], float], a: float, b: float, steps: int = 1000
) -> float:
    """Definite integral of f(x) from a to b using composite Simpson's 1/3 rule."""
    if steps < 2:
        raise ValueError("steps must be >= 2.")
    if steps % 2 != 0:
        steps += 1
    h = (b - a) / steps
    total = f(a) + f(b)
    for i in range(1, steps):
        weight = 4.0 if i % 2 == 1 else 2.0
        total += weight * f(a + i * h)
    return total * h / 3.0


def solve_ode_rk4(
    dy_dx: Callable[[float, float], float],
    x0: float,
    y0: float,
    x_end: float,
    steps: int = 100,
) -> List[Tuple[float, float]]:
    """Solve first-order ODE dy/dx = f(x, y) using 4th-order Runge-Kutta (RK4)."""
    if steps < 1:
        raise ValueError("steps must be >= 1.")
    h = (x_end - x0) / steps
    x, y = float(x0), float(y0)
    trajectory: List[Tuple[float, float]] = [(x, y)]
    for _ in range(steps):
        k1 = dy_dx(x, y)
        k2 = dy_dx(x + 0.5 * h, y + 0.5 * h * k1)
        k3 = dy_dx(x + 0.5 * h, y + 0.5 * h * k2)
        k4 = dy_dx(x + h, y + h * k3)
        y = y + (h / 6.0) * (k1 + 2 * k2 + 2 * k3 + k4)
        x = x + h
        trajectory.append((x, y))
    return trajectory
