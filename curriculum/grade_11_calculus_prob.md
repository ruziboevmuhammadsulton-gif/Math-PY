# Grade 11 & University Prep: Calculus, Probability, Complex Numbers & Linear Algebra

Complete senior-year & university entrance curriculum (SAT, DTM, ЕГЭ, Politecnico / TTPU Calculus I & Linear Algebra).

---

## 1. Limits & Continuity

- $\lim_{x \to 0} \dfrac{\sin x}{x} = 1$, $\quad \lim_{x \to 0} \dfrac{1 - \cos x}{x^2} = \dfrac{1}{2}$
- $\lim_{x \to \infty} \left(1 + \dfrac{1}{x}\right)^x = e \approx 2.71828$
- $\lim_{x \to 0} \dfrac{e^x - 1}{x} = 1$, $\quad \lim_{x \to 0} \dfrac{\ln(1 + x)}{x} = 1$
- **L'Hôpital's Rule** ($\frac{0}{0}$ or $\frac{\infty}{\infty}$): $\lim_{x\to a}\dfrac{f(x)}{g(x)} = \lim_{x\to a}\dfrac{f'(x)}{g'(x)}$

## 2. Derivatives

- **Rules:**
  - $(u \pm v)' = u' \pm v'$
  - **Product Rule:** $(uv)' = u'v + uv'$
  - **Quotient Rule:** $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$
  - **Chain Rule:** $(f(g(x)))' = f'(g(x)) \cdot g'(x)$
- **Standard Derivatives:**
  - $(C)' = 0$, $\quad (x^n)' = n x^{n-1}$, $\quad (\sqrt{x})' = \dfrac{1}{2\sqrt{x}}$
  - $(e^x)' = e^x$, $\quad (a^x)' = a^x \ln a$, $\quad (\ln x)' = \dfrac{1}{x}$
  - $(\sin x)' = \cos x$, $\quad (\cos x)' = -\sin x$, $\quad (\tan x)' = \dfrac{1}{\cos^2 x}$
  - $(\arcsin x)' = \dfrac{1}{\sqrt{1 - x^2}}$, $\quad (\arctan x)' = \dfrac{1}{1 + x^2}$
- **Tangent Line at $x_0$:** $y = f(x_0) + f'(x_0)(x - x_0)$

## 3. Integrals

- **Fundamental Theorem (Newton–Leibniz):**
  $$\int_a^b f(x)\,dx = F(b) - F(a), \quad F'(x) = f(x)$$
- **Standard Antiderivatives:**
  - $\int x^n\,dx = \dfrac{x^{n+1}}{n+1} + C \; (n \neq -1)$, $\quad \int \dfrac{1}{x}\,dx = \ln|x| + C$
  - $\int e^x\,dx = e^x + C$, $\quad \int \sin x\,dx = -\cos x + C$, $\quad \int \cos x\,dx = \sin x + C$
- **Integration by Parts:** $\int u\,dv = uv - \int v\,du$
- **Numerical Simpson's Rule:** Implemented in `math_py/calculus.py` (`integrate_simpson`).

## 4. Complex Numbers

- $z = a + bi, \quad i^2 = -1$
- **Modulus & Conjugate:** $|z| = \sqrt{a^2 + b^2}$, $\quad \bar{z} = a - bi$, $\quad z\bar{z} = a^2 + b^2$
- **Euler's Formula:** $e^{i\theta} = \cos\theta + i\sin\theta$, $\quad e^{i\pi} + 1 = 0$
- **De Moivre's Theorem:** $[r(\cos\theta + i\sin\theta)]^n = r^n(\cos n\theta + i\sin n\theta)$

## 5. Combinatorics, Probability & Statistics

- **Permutations:** $P_n = n!$, $\quad A_n^k = \dfrac{n!}{(n - k)!}$
- **Combinations:** $C_n^k = \binom{n}{k} = \dfrac{n!}{k!(n - k)!}$
- **Binomial Theorem:** $(a + b)^n = \sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k$
- **Conditional Probability & Bayes:** $P(A \mid B) = \dfrac{P(A \cap B)}{P(B)} = \dfrac{P(B \mid A)P(A)}{P(B)}$
- **Binomial Distribution:** $P(X = k) = \binom{n}{k}p^k(1 - p)^{n-k}$
- **Mean & Standard Deviation:** $\mu = \dfrac{1}{n}\sum x_i$, $\quad \sigma = \sqrt{\dfrac{1}{n}\sum (x_i - \mu)^2}$

## 6. Matrices & Linear Algebra (University Bridge)

- **2×2 Determinant:** $\det\begin{pmatrix}a & b \\ c & d\end{pmatrix} = ad - bc$
- **Inverse Matrix:** $A \cdot A^{-1} = I$ (exists iff $\det(A) \neq 0$)
- **Eigenvalues:** $\det(A - \lambda I) = 0$
- Implemented in `math_py/linear_algebra.py` (`determinant`, `matrix_inverse`, `eigenvalues_2x2`).
