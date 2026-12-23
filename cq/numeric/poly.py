"""Polynomials."""



import numpy as np
from numpy.typing import ArrayLike, NDArray
from types import NotImplementedType



__all__ = (
    'discriminant', 'dimker', 'span_diff'
)



def discriminant(p: ArrayLike) -> NDArray|NotImplementedType:
    """Return the discriminant.
    
    References
    ----------
    - [Wikipedia - Discriminant - Low degrees](https://en.wikipedia.org/wiki/Discriminant#Low_degrees)
    """
    p = np.asarray(p)
    if p.ndim not in {1, 2}:
        raise ValueError('p must be one or two dimensional')
    
    match p.shape[-1]:
        case 3: #degree 2
            c, b, a = np.moveaxis(p, -1, 0)
            return b**2 - 4*a*c
        case 4: #degree 3
            d, c, b, a = np.moveaxis(p, -1, 0)
            return b**2*c**2 - 4*a*c**3 - 4*b**3*d - 27*a**2*d**2 + 18*a*b*c*d
        case _:
            return NotImplemented


def dimker(A: ArrayLike) -> int:
    r"""Return the dimensionality of the kernel.
    
    $$
        \dim\ker A
    $$
    
    Uses SVD. Zero tolerance acc. to [`numpy.linalg.matrix_rank`](https://numpy.org/doc/stable/reference/generated/numpy.linalg.matrix_rank.html).
    
    Parameters
    ----------
    A
        Matrix.
    
    Returns
    -------
    :
        Dimensionality of the kernel.
    
    References
    ----------
    - [`numpy.linalg.matrix_rank`](https://numpy.org/doc/stable/reference/generated/numpy.linalg.matrix_rank.html)
    """
    A = np.asarray(A, np.float64)
    if not A.ndim == 2:
        raise ValueError('A must be two dimensional')
    S = np.linalg.svd(A, compute_uv=False)
    tol = S[0] * max(A.shape) * np.finfo(float).eps
    return A.shape[1] - sum(map(int, S>tol))

def span_diff(A: ArrayLike, B: ArrayLike) -> NDArray:
    A, B = np.asarray(A), np.asarray(B)
    C = B - A @ (A.T @ B)
    U, S, _ = np.linalg.svd(C, full_matrices=False)
    tol = S[0] * max(C.shape) * np.finfo(float).eps
    return U[:, :sum(map(int, S>tol))]
