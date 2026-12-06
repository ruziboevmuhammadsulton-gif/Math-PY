# Grades 9–10: Trigonometry, Logarithms, Sequences, Vectors & Stereometry

Advanced high-school mathematics covering all trigonometric identities, exponential/logarithmic equations, sequences, vectors, and 3D solid geometry.

---

## 1. Sequences & Progressions

- **Arithmetic Progression (AP):**
  - $a_n = a_1 + (n - 1)d$, $\quad S_n = \dfrac{a_1 + a_n}{2}n = \dfrac{2a_1 + (n-1)d}{2}n$
- **Geometric Progression (GP):**
  - $b_n = b_1 q^{n-1}$, $\quad S_n = b_1\dfrac{q^n - 1}{q - 1} \; (q \neq 1)$
  - Infinite converging GP ($|q| < 1$): $S_\infty = \dfrac{b_1}{1 - q}$

## 2. Trigonometry

- **Fundamental Identities:**
  - $\sin^2\alpha + \cos^2\alpha = 1$
  - $\tan\alpha = \dfrac{\sin\alpha}{\cos\alpha}$, $\quad \cot\alpha = \dfrac{\cos\alpha}{\sin\alpha}$, $\quad \tan\alpha \cdot \cot\alpha = 1$
  - $1 + \tan^2\alpha = \dfrac{1}{\cos^2\alpha}$, $\quad 1 + \cot^2\alpha = \dfrac{1}{\sin^2\alpha}$
- **Angle Addition:**
  - $\sin(\alpha \pm \beta) = \sin\alpha\cos\beta \pm \cos\alpha\sin\beta$
  - $\cos(\alpha \pm \beta) = \cos\alpha\cos\beta \mp \sin\alpha\sin\beta$
  - $\tan(\alpha \pm \beta) = \dfrac{\tan\alpha \pm \tan\beta}{1 \mp \tan\alpha\tan\beta}$
- **Double & Half Angle:**
  - $\sin 2\alpha = 2\sin\alpha\cos\alpha$
  - $\cos 2\alpha = \cos^2\alpha - \sin^2\alpha = 2\cos^2\alpha - 1 = 1 - 2\sin^2\alpha$
  - $\sin^2\alpha = \dfrac{1 - \cos 2\alpha}{2}$, $\quad \cos^2\alpha = \dfrac{1 + \cos 2\alpha}{2}$
- **Triangles:**
  - **Law of Sines:** $\dfrac{a}{\sin A} = \dfrac{b}{\sin B} = \dfrac{c}{\sin C} = 2R$
  - **Law of Cosines:** $c^2 = a^2 + b^2 - 2ab\cos C$

## 3. Exponents & Logarithms

- Definition: $\log_a b = x \iff a^x = b \quad (a > 0, a \neq 1, b > 0)$
- $a^{\log_a b} = b$, $\quad \log_a 1 = 0$, $\quad \log_a a = 1$
- $\log_a(xy) = \log_a x + \log_a y$, $\quad \log_a\!\left(\dfrac{x}{y}\right) = \log_a x - \log_a y$
- $\log_a(x^k) = k\log_a x$, $\quad \log_{a^m}(b^n) = \dfrac{n}{m}\log_a b$
- **Change of Base:** $\log_a b = \dfrac{\log_c b}{\log_c a} = \dfrac{\ln b}{\ln a}$

## 4. Coordinate Geometry & Vectors

- **Distance:** $d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$
- **Circle Equation:** $(x - x_0)^2 + (y - y_0)^2 = R^2$
- **Dot Product:** $\vec{u}\cdot\vec{v} = u_x v_x + u_y v_y + u_z v_z = |\vec{u}||\vec{v}|\cos\theta$

## 5. 3D Solid Geometry (Stereometry)

| Solid | Lateral / Surface Area | Volume |
| --- | --- | --- |
| **Prism** | $S_{\text{lat}} = P_{\text{base}} \cdot h$ | $V = S_{\text{base}} \cdot h$ |
| **Pyramid** | $S_{\text{lat}} = \frac{1}{2}P_{\text{base}} \cdot l$ (regular) | $V = \frac{1}{3}S_{\text{base}} \cdot h$ |
| **Cylinder** | $S_{\text{lat}} = 2\pi rh$, $S = 2\pi r(r + h)$ | $V = \pi r^2 h$ |
| **Cone** | $S_{\text{lat}} = \pi rl$, $S = \pi r(r + l)$, $l=\sqrt{r^2+h^2}$ | $V = \frac{1}{3}\pi r^2 h$ |
| **Sphere** | $S = 4\pi r^2$ | $V = \frac{4}{3}\pi r^3$ |
