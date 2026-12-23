# Algorithm

From the density $\vec{g}$ ([$n=h_0\sum_jg_jh_j$](../products/series_representation_where_there_shouldnt_be_one.md)) to all its ensembles and kinetic energies:

1. Find the $2D$ zeros of $p_n$ and keep one of each conjugate pair.
2. Multiply out all $2^{D-1}$ [flips](root_flipping.md#solution).
3. Keep the ones with $\vec{u}^T\vec{u}=0$ ([Pauli Test](pauli_test.md)).
4. $\vec{\phi_1}=\Re\,\vec{u}$, $\vec{\phi_2}=\Im\,\vec{u}$ and $\braket{\hat{T}}=\vec{u}^\dagger T\vec{u}$.

```python
from itertools import product
import numpy as np
from numpy.polynomial.hermite import hermgauss, hermroots
from scipy.special import factorial
from cq.numeric import hermfval, hermfkin

def density_zeros(g):
    """Return one zero of every conjugate pair of the density polynomial."""
    j = np.arange(len(g))
    z = hermroots(g / np.sqrt(2.0**j*factorial(j)))
    upper, real = z[z.imag > 0], np.sort(z[z.imag == 0].real)
    return np.concatenate((upper, (real[0::2]+real[1::2])/2)) #real ones are double

def flips(z):
    """Return coefficients u, defects A & kinetic energies T of all flips."""
    D = len(z)
    eps = np.array([(1, *e) for e in product((1, -1), repeat=D-1)])
    x, w = hermgauss(D+1)
    p = np.prod(x[:, np.newaxis] - (z.real+1j*eps*z.imag)[:, np.newaxis, :], axis=-1)
    u = (w*p) @ (hermfval(np.eye(D+1), x) * np.exp(x**2/2)).T
    u *= np.sqrt(2) / np.linalg.norm(u, axis=-1, keepdims=True)
    return u, np.sum(u**2, axis=-1), hermfkin(u).real
```

Example:

```python
from cq.numeric import rand_ortho_pair, states_to_density, rho_to_g

v, w = rand_ortho_pair(10+1)
g = rho_to_g(states_to_density(v, w))

u, A, T = flips(density_zeros(g))
i = np.argmin(np.abs(A))
print(T[i], hermfkin(v)+hermfkin(w)) #the same
```

## Why it is stable

The polynomials never get expanded into powers of $x$.

- [`hermroots`](https://numpy.org/doc/stable/reference/generated/numpy.polynomial.hermite.hermroots.html) finds the zeros directly from the Hermite coefficients as eigenvalues.
- The flips are only evaluated as products $\prod_j(x-\zeta_j)$ at the $D+1$ nodes of the [Gauss-Hermite quadrature](https://en.wikipedia.org/wiki/Gauss%E2%80%93Hermite_quadrature). It integrates $e^{-x^2}$ times a polynomial up to degree $2D+1$ exactly, enough for the coefficients $u_j=\int rh_j$ of degree $\leq2D$.
- The leading coefficient isn't needed, the normalisation $\vec{u}^\dagger\vec{u}=2$ replaces it.

!!! warning "Vanishing top coefficients"

    If the density has a lower degree than $\vec{g}$ has room for, cut off the vanishing top coefficients first. Otherwise there are zeros at infinity.

## Accuracy

Random orthonormal pairs (`rand_ortho_pair`), 12 per degree, 5 for the last:

| $D$ | candidates | $\lvert A\rvert$ of the pair, largest | $\lvert A\rvert$ of the others, smallest | error of $T$, median | error of $T$, largest |
|---|---|---|---|---|---|
| 4 | 8 | $1\cdot10^{-13}$ | $2\cdot10^{-2}$ | $3\cdot10^{-15}$ | $2\cdot10^{-14}$ |
| 8 | 128 | $8\cdot10^{-13}$ | $3\cdot10^{-3}$ | $9\cdot10^{-14}$ | $5\cdot10^{-13}$ |
| 10 | 512 | $6\cdot10^{-12}$ | $1\cdot10^{-3}$ | $5\cdot10^{-13}$ | $4\cdot10^{-11}$ |
| 12 | 2048 | $2\cdot10^{-11}$ | $3\cdot10^{-3}$ | $4\cdot10^{-12}$ | $6\cdot10^{-11}$ |
| 14 | 8192 | $5\cdot10^{-10}$ | $1\cdot10^{-3}$ | $3\cdot10^{-11}$ | $6\cdot10^{-10}$ |
| 16 | 32768 | $1\cdot10^{-9}$ | $1\cdot10^{-3}$ | $6\cdot10^{-10}$ | $3\cdot10^{-9}$ |

The passing flip can always be told apart from the others, by at least six orders of magnitude. Degree 10 takes a few milliseconds.

The limit is the number of flips, which doubles with every degree.

## Test at degree 10

A random pair of degree 10, of which the algorithm only sees the density. Exactly one of the 512 flips passes, and it is the pair:

![Left: the 20 zeros of the density polynomial, one of each conjugate pair belongs to the wavefunctions. Right: defect over kinetic energy for all 512 flips, one lies ten orders of magnitude below the others.](degree_10_flips.png)

And what if the degree isn't known, or chosen too small? The same density fitted with ensembles of increasing degree, once for the random pair (*uniform*) and once with its higher coefficients damped by $0.6^j$ (*damped*):

![Densities, distance to the given density and kinetic energy for increasing degree. The distance of the refined fits shrinks steadily, the kinetic energy jumps around and only hits the true value at degree 10.](degree_10_fits.png)

- *closest density*: closest density of degree $D$, orthonormality ignored.
- *algorithm*: flip of it with the smallest $|A|$, orthonormalised.
- *refined*: closest density of an orthonormal pair that was found by a local search starting at the flips.

!!! danger "No convergence"

    The density converges, the kinetic energy doesn't. The damped pair has $T\approx1.185$. At $D=8$ the density is already matched to $10^{-3}$, but by an ensemble with $T\approx5.022$. Only at the exact degree $D=10$ the kinetic energy snaps into place, there with an error below $10^{-9}$.

The reason is the selection. An error in the density gives the right flip a small defect. As soon as this defect is as large as the smallest one of the many others, a wrong flip wins. In the test this happened for relative density errors between $10^{-6}$ and $10^{-4}$ (damped) and between $10^{-4}$ and $10^{-2}$ (uniform). Below that, the error of the kinetic energy is proportional to the error of the density.

So the algorithm is made for densities that are known precisely and really are of finite degree, not for measured or approximated ones.

[Notebook](degree_10_test.ipynb)
