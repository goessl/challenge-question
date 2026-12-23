# Fitting a Density

From the [last site](even_better_product.md) we know that the density of wavefunctions of degree $D$ can be written as

$$
    n(x) = \frac{1}{\sqrt[4]{\pi}}\sum_{j=0}^{2D}(\vec{g}_2)_jh_j(\sqrt{2}x) \ .
$$

But what if we only have equidistant points $x_i$ and values $y_i=n(x_i)$, and are looking for $\vec{g}_2$?

## Linear system

The density is linear in $\vec{g}_2$, so every point gives one linear equation:

$$
    \begin{aligned}
        y_i &= \frac{1}{\sqrt[4]{\pi}}\sum_jh_j(\sqrt{2}x_i)(\vec{g}_2)_j &&\mid A_{ij}\overset{!}{=}\frac{1}{\sqrt[4]{\pi}}h_j(\sqrt{2}x_i) \\
        \vec{y} &= A\vec{g}_2
    \end{aligned}
$$

There are more points than coefficients, so we take the $\vec{g}_2$ with the smallest squared error:

$$
    \begin{aligned}
        0 &\overset{!}{=} \nabla_{\vec{g}_2}|A\vec{g}_2-\vec{y}|^2 \\
        &= 2A^T(A\vec{g}_2-\vec{y}) \\
        \Rightarrow \quad A^TA\vec{g}_2 &= A^T\vec{y}
    \end{aligned}
$$

## Why it is stable

The Hermite functions are orthonormal, so the columns of $A$ are orthogonal:

$$
    \begin{aligned}
        &(A^TA)_{jk} \\
        &= \sum_iA_{ij}A_{ik} &&\mid A_{ij}=\frac{1}{\sqrt[4]{\pi}}h_j(\sqrt{2}x_i) \\
        &= \frac{1}{\sqrt{\pi}}\sum_ih_j(\sqrt{2}x_i)h_k(\sqrt{2}x_i) &&\mid \sum_if(x_i)\Delta x\approx\int_\mathbb{R}f(x)\,\mathrm{d}x \\
        &\approx \frac{1}{\sqrt{\pi}\Delta x}\int_\mathbb{R}h_j(\sqrt{2}x)h_k(\sqrt{2}x)\,\mathrm{d}x &&\mid \sqrt{2}x\to x \\
        &= \frac{1}{\sqrt{2\pi}\Delta x}\int_\mathbb{R}h_j(x)h_k(x)\,\mathrm{d}x &&\mid \int_\mathbb{R}h_jh_k=\delta_{jk} \\
        &= \frac{1}{\sqrt{2\pi}\Delta x}\delta_{jk}
    \end{aligned}
$$

There is nothing left to invert. Every coefficient is just a projection:

$$
    \vec{g}_2 \approx \sqrt{2\pi}\Delta x\,A^T\vec{y} \qquad \Leftrightarrow \qquad (\vec{g}_2)_j \approx \sqrt{2}\sqrt[4]{\pi}\int_\mathbb{R}n(x)h_j(\sqrt{2}x)\,\mathrm{d}x
$$

Errors $\delta\vec{y}$ of the values are passed on, but not amplified:

$$
    |\delta\vec{g}_2| \lesssim \sqrt[4]{2\pi}\sqrt{\Delta x}\,|\delta\vec{y}|
$$

The sum is as good as the integral if the points resolve the highest function $h_{2D}(\sqrt{2}x)$. It oscillates for $|\sqrt{2}x|<\sqrt{4D+1}$, with a wavenumber of at most $\sqrt{2}\sqrt{4D+1}$. So the points should have

- a range of at least $|x|\leq\sqrt{2D+\frac{1}{2}}$ and
- a spacing of at most $\Delta x=\frac{\pi}{\sqrt{8D+2}}$.

For $D=9$ that's $|x|\leq4.3$ and $\Delta x=0.36$, so only about 25 points.

## Why not fit the polynomial?

One could also get rid of the Gaussian first and fit the polynomial $p(x)=n(x)e^{x^2}$ to $y_ie^{x_i^2}$. But

$$
    \sum_i\left(p(x_i)-y_ie^{x_i^2}\right)^2 = \sum_ie^{2x_i^2}\left(n(x_i)-y_i\right)^2
$$

is the same fit with the weights $e^{2x_i^2}$. At $x=4$ that's already $8\cdot10^{13}$, so only the outermost points count, and with them their rounding errors.

## Function

```python
import numpy as np
from cq.numeric import hermfval

def fit_g2(x, y, D):
    """Return g2 of the density with values y at the points x."""
    A = np.pi**(-1/4) * hermfval(np.eye(2*D+1), np.sqrt(2)*x).T
    return np.linalg.lstsq(A, y)[0]
```

For random ensembles of degree 9, 20 & 30 and 1000 points this returns $\vec{g}_2$ with an error of about $10^{-15}$.

!!! tip "Unknown degree"

    Because of the orthogonality the coefficients don't depend on the chosen $D$. If it is too high, the superfluous ones are just zero.
