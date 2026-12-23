"""Hermite functions.

TODO: Stabilise for higher degrees or throw when becoming inexact.
"""



from math import factorial, comb, sqrt
from functools import cache
import numpy as np
from numpy.typing import ArrayLike, NDArray
from scipy.special import factorial as spyfactorial



__all__ = (
    'hermfval', 'hermfder', 'hermfkin', 'hermfpmul_coeffs', 'hermfpmul',
    'hermfpmul2_coeffs', 'hermfpmul2'
)



def hermfval(f: ArrayLike, x: ArrayLike) \
        -> np.float64|NDArray[np.float64]:
    r"""Return the evaluation of Hermite function series `f` at point `x`.
    
    $$
        \sum_jf_jh_j(x)
    $$
    
    Parameters
    ----------
    f
        Hermite function series as a 1D array
        or multiple Hermite function series as rows in a 2D array.
    x
        Evaluation point(s), of any shape.
    
    Returns
    -------
    :
        Value(s) of shape `f.shape[:-1]+x.shape`.
    """
    f, x = np.asarray(f), np.asarray(x)
    if f.ndim not in {1, 2}:
        raise ValueError('f must be one or two dimensional')
    if not f.shape[-1] >= 1:
        raise ValueError('f must have at least 1 coefficient (numpy.hermval is buggy)')
    
    j = np.arange(f.shape[-1], dtype=np.uint64)
    factors = np.sqrt(2**j * spyfactorial(j) * np.sqrt(np.pi))
    return np.exp(-x**2/2) * np.polynomial.hermite.hermval(
            x, np.moveaxis(f/factors, -1, 0))

def hermfder(f: ArrayLike) -> NDArray:
    r"""Return the derivative of a Hermite function series.
    
    $$
        f'
    $$
    
    Parameters
    ----------
    f
        Hermite function series as a 1D array
        or multiple Hermite function series as rows in a 2D array.
    
    Returns
    -------
    :
        Derivative(s).
    
    Notes
    -----
    $$
        \begin{aligned}
            h'_j &= \sqrt{\frac{j}{2}}h_{j-1}-\sqrt{\frac{j+1}{2}}h_{j+1} \\
            f' &= \sum_j f_jh_j' \\
            &\qquad\mid h'_j=\sqrt{\frac{j}{2}}h_{j-1}-\sqrt{\frac{j+1}{2}}h_{j+1} \\
            &= \sum_j f_j\left(\sqrt{\frac{j}{2}}h_{j-1}-\sqrt{\frac{j+1}{2}}h_{j+1}\right) \\
            &= \sum_{j=0}^\infty f_j\sqrt{\frac{j}{2}}h_{j-1} - \sum_{j=0}^\infty f_j\sqrt{\frac{j+1}{2}}h_{j+1} \\
            &\qquad\mid j-1\to j\ \&\ j+1\to j \\
            &= \sum_{j=-1}^\infty\sqrt{\frac{j+1}{2}}f_{j+1}h_j - \sum_{j=1}^\infty\sqrt{\frac{j}{2}}f_{j-1}h_j \\
            &\qquad\mid -0+0=-\sqrt{\frac{-1+1}{2}}f_{-1+1}h_{-1}+\sqrt{\frac{0}{2}}f_{0-1}h_0 \\
            &= \sum_{j=0}^\infty\sqrt{\frac{j+1}{2}}f_{j+1} h_j - \sum_{j=0}^\infty\sqrt{\frac{j}{2}}f_{j-1}h_j \\
            &= \sum_j\left(\sqrt{\frac{j+1}{2}}f_{j+1}-\sqrt{\frac{j}{2}}f_{j-1}\right)h_j
        \end{aligned}
    $$
    
    See also
    --------
    - [`hermfkin`][cq.numeric.hermf.hermfkin]
    - [`symbolic.hermfder`][cq.symbolic.hermf.hermfder]
    
    References
    ----------
    - [Wikipedia - Hermite polynomials - Recursion relation](https://en.wikipedia.org/wiki/Hermite_polynomials#Recursion_relation)
    """
    f = np.asarray(f)
    if f.ndim not in {1, 2}:
        raise ValueError('f must be one or two dimensional')
    
    factors = np.sqrt(np.arange(1, f.shape[-1]+1, dtype=np.uint64) / 2)
    r = np.zeros(f.shape[:-1]+(f.shape[-1]+1,),
            dtype=np.result_type(f.dtype, np.float64))
    r[..., :-2] = factors[:-1] * f[..., 1:]
    r[..., 1:] -= factors * f
    return r

def hermfkin(f: ArrayLike) -> np.float64|NDArray:
    r"""Return the kinetic energy of a Hermite function series.
    
    $$
        T[f] = -\frac{1}{2}\int_\mathbb{R}f''(x)f(x)\,\mathrm{d}x = +\frac{1}{2}\int_\mathbb{R}f'(x)^2\,\mathrm{d}x = \frac{||f'||_{L_\mathbb{R}^2}^2}{2}
    $$
    
    Parameters
    ----------
    f
        Hermite function series as a 1D array
        or multiple Hermite function series as rows in a 2D array.
    
    Returns
    -------
    :
        Kinetic energy/energies.
    
    See also
    --------
    - [`hermfder`][cq.numeric.hermf.hermfder]
    - [`symbolic.hermfkin`][cq.symbolic.hermf.hermfkin]
    """
    fp = hermfder(f)
    return np.sum(np.conjugate(fp)*fp, axis=-1) / 2

@cache
def hermfpmul_coeffs(i: int, j: int) \
        -> tuple[NDArray[np.uint64], NDArray[np.float64]]:
    r"""Return the pseudo product coefficients of two Hermite functions.
    
    $$
        k, c_k \qquad c_k=\frac{\sqrt{i!j!(i+j-2k)!}}{k!(i-k)!(j-k)!}
    $$
    
    Parameters
    ----------
    i, j
        Degrees.
    
    Returns
    -------
    :
        Indices $i+j-2k$ & coefficients $c_k$, descending in index.
    
    Notes
    -----
    Cached, and both returned arrays are read-only, so callers must not
    modify them.
    
    See also
    --------
    - [`hermfpmul`][cq.numeric.hermf.hermfpmul]
    
    References
    ----------
    - [Wikipedia - Hermite polynomials](https://en.wikipedia.org/wiki/Hermite_polynomials)
    """
    k = np.arange(min(i, j)+1, dtype=np.uint64)
    indices = i + j - 2*k
    coefficients = np.sqrt(
            factorial(i) * factorial(j) * spyfactorial(i+j-2*k)) \
            / (spyfactorial(k) * spyfactorial(i-k) * spyfactorial(j-k))
    indices.flags.writeable = coefficients.flags.writeable = False
    return indices, coefficients

def hermfpmul(f: ArrayLike, g: ArrayLike) -> NDArray:
    r"""Return the pseudo product of two Hermite function series.
    
    $$
        m \qquad fg=mh_0, \ m=\sum_jm_jh_j
    $$
    
    Parameters
    ----------
    f, g
        Hermite function series as 1D arrays
        or multiple Hermite function series as rows in 2D arrays.
    
    Returns
    -------
    :
        Pseudo product.
    
    Notes
    -----
    $$
        \begin{aligned}
            &h_i(x)h_j(x) &&\mid h_j(x)=\frac{e^{-\frac{x^2}{2}}}{\sqrt{2^jj!\sqrt{\pi}}}H_j(x) \\
            &= \frac{e^{-x^2}}{\sqrt{2^{i+j}i!j!\pi}}H_i(x)H_j(x) &&\mid H_iH_j=\sum_{k=0}^{\min\{i,j\}}2^kk!\binom{i}{k}\binom{j}{k}H_{i+j-2k} \\
            &= \frac{e^{-x^2}}{\sqrt{2^{i+j}i!j!\pi}}\sum_{k=0}^{\min\{i,j\}}2^kk!\binom{i}{k}\binom{j}{k}H_{i+j-2k}(x) &&\mid h_k(x)=\frac{e^{-\frac{x^2}{2}}}{\sqrt{2^kk!\sqrt{\pi}}}H_k(x) \\
            &= \frac{e^{-\frac{x^2}{2}}}{\sqrt{i!j!\sqrt{\pi}}}\sum_{k=0}^{\min\{i,j\}}k!\binom{i}{k}\binom{j}{k}\sqrt{(i+j-2k)!}h_{i+j-2k}(x) &&\mid h_0(x)=\frac{e^{-\frac{x^2}{2}}}{\sqrt[4]{\pi}} \\
            &= h_0(x)\sum_{k=0}^{\min\{i,j\}}k!\binom{i}{k}\binom{j}{k}\sqrt{\frac{(i+j-2k)!}{i!j!}}h_{i+j-2k}(x) \\
            &= h_0(x)\sum_{k=0}^{\min\{i,j\}}\frac{\sqrt{i!j!(i+j-2k)!}}{k!(i-k)!(j-k)!}h_{i+j-2k}(x)
        \end{aligned}
    $$
    
    Reference implementation
    
    ```python
    def hermfmul(f: Sequence, g: Sequence) -> list:
        r = [0] * (len(f)+len(g)-1)
        for i, fi in enumerate(f):
            for j, gj in enumerate(g):
                for k in range(min(i, j)+1):
                    r[i+j-2*k] += fi * gj \
                            * factorial(k)*comb(i, k)*comb(j, k) \
                            * sqrt(factorial(i+j-2*k) \
                            / (factorial(i)*factorial(j)))
        return r
    ```
    
    See also
    --------
    - [`hermfpmul_coeffs`][cq.numeric.hermf.hermfpmul_coeffs]
    - [`hermfpmul2`][cq.numeric.hermf.hermfpmul2]
    - [`symbolic.hermfpmul`][cq.symbolic.hermf.hermfpmul]
    """
    f, g = np.asarray(f), np.asarray(g)
    if not {f.ndim, g.ndim} <= {1, 2}:
        raise ValueError('f & g must be one or two dimensional')
    
    r = np.zeros(np.broadcast_shapes(f.shape[:-1], g.shape[:-1])
                 + (f.shape[-1]+g.shape[-1]-1,),
            dtype=np.result_type(f, g, np.float64))
    for i in range(f.shape[-1]):
        for j in range(g.shape[-1]):
            indices, coefficients = hermfpmul_coeffs(i, j)
            r[..., indices] += f[..., i, np.newaxis] * g[..., j, np.newaxis] \
                    * coefficients
    return r

@cache
def hermfpmul2_coeffs(i: int, j: int) \
        -> tuple[NDArray[np.uint64], NDArray[np.float64]]:
    r"""Return the scaled pseudo product coefficients of two Hermite functions.
    
    $$
        k, c_k \qquad c_k=\frac{(-1)^k}{2^kk!}\sqrt{\frac{i!j!}{2^{i+j}(i+j-2k)!}}\sum_{l=0}^{\min\{i,j,k\}}(-4)^l\binom{k}{l}\binom{i+j-2l}{i-l}
    $$
    
    Parameters
    ----------
    i, j
        Degrees.
    
    Returns
    -------
    :
        Indices $i+j-2k$ & coefficients $c_k$, descending in index.
    
    Notes
    -----
    Cached, and both returned arrays are read-only, so callers must not
    modify them.
    
    The alternating sum is calculated exactly with integers.
    
    See also
    --------
    - [`hermfpmul2`][cq.numeric.hermf.hermfpmul2]
    
    References
    ----------
    - [Wikipedia - Hermite polynomials](https://en.wikipedia.org/wiki/Hermite_polynomials)
    """
    indices = i + j - 2*np.arange((i+j)//2+1, dtype=np.uint64)
    coefficients = np.array([
            (-1)**k * sum((-4)**l * comb(k, l)*comb(i+j-2*l, i-l)
                          for l in range(min(i, j, k)+1)) \
            / (2**k*factorial(k)) \
            * sqrt(factorial(i)*factorial(j)
                    / (2**(i+j)*factorial(i+j-2*k)))
            for k in range((i+j)//2+1)], dtype=np.float64)
    indices.flags.writeable = coefficients.flags.writeable = False
    return indices, coefficients

def hermfpmul2(f: ArrayLike, g: ArrayLike) -> NDArray:
    r"""Return the scaled pseudo product of two Hermite function series.
    
    $$
        m \qquad f(x)g(x)=\frac{1}{\sqrt[4]{\pi}}\sum_jm_jh_j(\sqrt{2}x)
    $$
    
    More stable for higher degrees than `hermfpmul`.
    
    Parameters
    ----------
    f, g
        Hermite function series as 1D arrays
        or multiple Hermite function series as rows in 2D arrays.
    
    Returns
    -------
    :
        Scaled pseudo product.
    
    Notes
    -----
    $$
        \begin{aligned}
            &h_i(x)h_j(x) &&\mid h_j(x)=\frac{e^{-\frac{x^2}{2}}}{\sqrt{2^jj!\sqrt{\pi}}}H_j(x) \\
            &= \frac{e^{-x^2}}{\sqrt{2^{i+j}i!j!\pi}}H_i(x)H_j(x) \\
            &\qquad\mid H_i(x)H_j(x)=\frac{1}{\sqrt{2}^{i+j}}\sum_{k=0}^{\lfloor\frac{i+j}{2}\rfloor}\frac{(-1)^ki!j!}{k!(i+j-2k)!}b_{ijk}H_{i+j-2k}(\sqrt{2}x), \ b_{ijk}=\sum_{l=0}^{\min\{i,j,k\}}(-4)^l\binom{k}{l}\binom{i+j-2l}{i-l} \\
            &= \frac{e^{-x^2}}{2^{i+j}\sqrt{i!j!\pi}}\sum_{k=0}^{\lfloor\frac{i+j}{2}\rfloor}\frac{(-1)^ki!j!}{k!(i+j-2k)!}b_{ijk}H_{i+j-2k}(\sqrt{2}x) &&\mid h_j(\sqrt{2}x)=\frac{e^{-x^2}}{\sqrt{2^jj!\sqrt{\pi}}}H_j(\sqrt{2}x) \\
            &= \frac{1}{\sqrt[4]{\pi}}\sum_{k=0}^{\lfloor\frac{i+j}{2}\rfloor}\frac{(-1)^k}{2^kk!}\sqrt{\frac{i!j!}{2^{i+j}(i+j-2k)!}}\,b_{ijk}h_{i+j-2k}(\sqrt{2}x)
        \end{aligned}
    $$
    
    Reference implementation
    
    ```python
    def hermfpmul2(f: Sequence, g: Sequence) -> list:
        r = [0] * (len(f)+len(g)-1)
        for i, fi in enumerate(f):
            for j, gj in enumerate(g):
                for k in range((i+j)//2+1):
                    b = sum((-4)**l * comb(k, l)*comb(i+j-2*l, i-l)
                            for l in range(min(i, j, k)+1))
                    r[i+j-2*k] += fi * gj \
                            * (-1)**k * b / (2**k*factorial(k)) \
                            * sqrt(factorial(i)*factorial(j) \
                            / (2**(i+j)*factorial(i+j-2*k)))
        return r
    ```
    
    See also
    --------
    - [`hermfpmul2_coeffs`][cq.numeric.hermf.hermfpmul2_coeffs]
    - [`hermfpmul`][cq.numeric.hermf.hermfpmul]
    - [`symbolic.hermfpmul2`][cq.symbolic.hermf.hermfpmul2]
    """
    f, g = np.asarray(f), np.asarray(g)
    if not {f.ndim, g.ndim} <= {1, 2}:
        raise ValueError('f & g must be one or two dimensional')
    
    r = np.zeros(np.broadcast_shapes(f.shape[:-1], g.shape[:-1])
                 + (f.shape[-1]+g.shape[-1]-1,),
            dtype=np.result_type(f, g, np.float64))
    for i in range(f.shape[-1]):
        for j in range(g.shape[-1]):
            indices, coefficients = hermfpmul2_coeffs(i, j)
            r[..., indices] += f[..., i, np.newaxis] * g[..., j, np.newaxis] \
                    * coefficients
    return r
