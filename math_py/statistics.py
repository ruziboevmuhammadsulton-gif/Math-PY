"""Probability distributions, descriptive statistics, and linear regression."""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Sequence


@dataclass
class StatsSummary:
    count: int
    mean: float
    median: float
    variance: float
    std_dev: float
    minimum: float
    maximum: float


@dataclass
class RegressionResult:
    slope: float
    intercept: float
    r_squared: float

    def predict(self, x: float) -> float:
        return self.slope * x + self.intercept


def descriptive_stats(values: Sequence[float], sample: bool = True) -> StatsSummary:
    if not values:
        raise ValueError("Data sequence cannot be empty.")
    xs = sorted(float(v) for v in values)
    n = len(xs)
    mean = sum(xs) / n
    mid = n // 2
    median = xs[mid] if n % 2 == 1 else 0.5 * (xs[mid - 1] + xs[mid])
    denom = (n - 1) if (sample and n > 1) else n
    variance = sum((x - mean) ** 2 for x in xs) / denom
    return StatsSummary(
        count=n,
        mean=mean,
        median=median,
        variance=variance,
        std_dev=math.sqrt(variance),
        minimum=xs[0],
        maximum=xs[-1],
    )


def linear_regression(x: Sequence[float], y: Sequence[float]) -> RegressionResult:
    """Ordinary least squares linear regression y = m*x + b with R^2."""
    if len(x) != len(y) or len(x) < 2:
        raise ValueError("x and y must have identical lengths >= 2.")
    n = len(x)
    mx = sum(x) / n
    my = sum(y) / n
    sxx = sum((xi - mx) ** 2 for xi in x)
    if sxx == 0:
        raise ValueError("All x values are identical; slope is undefined.")
    sxy = sum((xi - mx) * (yi - my) for xi, yi in zip(x, y))
    slope = sxy / sxx
    intercept = my - slope * mx
    ss_tot = sum((yi - my) ** 2 for yi in y)
    ss_res = sum((yi - (slope * xi + intercept)) ** 2 for xi, yi in zip(x, y))
    r2 = 1.0 if ss_tot == 0 else 1.0 - ss_res / ss_tot
    return RegressionResult(slope=slope, intercept=intercept, r_squared=r2)


def normal_pdf(x: float, mu: float = 0.0, sigma: float = 1.0) -> float:
    if sigma <= 0:
        raise ValueError("sigma must be > 0.")
    z = (x - mu) / sigma
    return math.exp(-0.5 * z * z) / (sigma * math.sqrt(2.0 * math.pi))


def normal_cdf(x: float, mu: float = 0.0, sigma: float = 1.0) -> float:
    if sigma <= 0:
        raise ValueError("sigma must be > 0.")
    return 0.5 * (1.0 + math.erf((x - mu) / (sigma * math.sqrt(2.0))))


def binomial_pmf(n: int, k: int, p: float) -> float:
    if n < 0 or k < 0 or k > n:
        raise ValueError("Require 0 <= k <= n.")
    if not (0.0 <= p <= 1.0):
        raise ValueError("Probability p must be in [0, 1].")
    return math.comb(n, k) * (p**k) * ((1.0 - p) ** (n - k))
