r"""Accelerated nullspace for QuadraticElement235s.

Converts the problem on the quadratic extension field to a rational equation,
then scales to an integer equation and then uses pyflint routines.
$$
    \begin{aligned}
        \vec{0} &= A\vec{v} && \mathbb{Q}(\sqrt{2},\sqrt{3},\sqrt{5}) \\
        &\Updownarrow \quad \text{(decomposing $\sqrt{5}$)} \\
        \vec{0} &= \begin{pmatrix}
            A_{1,2,3,6}    & 5A_{5,10,15,30} \\
            A_{5,10,15,30} &  A_{1,2,3,6}
        \end{pmatrix}\begin{pmatrix}
            \vec{v}_{1,2,3,6} \\
            \vec{v}_{5,10,15,30}
        \end{pmatrix} && \mathbb{Q}(\sqrt{2},\sqrt{3}) \\
        &\Updownarrow \quad \text{(decomposing $\sqrt{3}$)} \\
        \vec{0} &= \begin{pmatrix}
            \begin{pmatrix}
                A_{1,2}   & 3A_{3,6} \\
                A_{3,6}   &  A_{1,2}
            \end{pmatrix} & 5\begin{pmatrix}
                A_{5,10}  & 3A_{15,30} \\
                A_{15,30} &  A_{5,10}
            \end{pmatrix} \\
            \begin{pmatrix}
                A_{5,10}  & 3A_{15,30} \\
                A_{15,30} &  A_{5,10}
            \end{pmatrix} & \begin{pmatrix}
                A_{1,2}   &  3A_{3,6} \\
                A_{3,6}   &   A_{1,2}
            \end{pmatrix}
        \end{pmatrix}\begin{pmatrix}
            \begin{pmatrix}
                \vec{v}_{1,2} \\
                \vec{v}_{3,6}
            \end{pmatrix} \\
            \begin{pmatrix}
                \vec{v}_{5,10} \\
                \vec{v}_{15,30}
            \end{pmatrix}
        \end{pmatrix} && \mathbb{Q}(\sqrt{2}) \\
        &\Updownarrow \quad \text{(decomposing $\sqrt{2}$)} \\
        \vec{0} &= \begin{pmatrix}
            \begin{pmatrix}
                \begin{pmatrix}
                    A_1    & 2A_2 \\
                    A_2    &  A_1
                \end{pmatrix} & 3\begin{pmatrix}
                    A_3    & 2A_6 \\
                    A_6    &  A_3
                \end{pmatrix} \\
                \begin{pmatrix}
                    A_3    & 2A_6 \\
                    A_6    &  A_3
                \end{pmatrix} & \begin{pmatrix}
                    A_1    & 2A_2 \\
                    A_2    &  A_1
                \end{pmatrix}
            \end{pmatrix} & 5\begin{pmatrix}
                \begin{pmatrix}
                    A_5    & 2A_{10} \\
                    A_{10} &  A_5
                \end{pmatrix} & 3\begin{pmatrix}
                    A_{15} & 2A_{30} \\
                    A_{30} &  A_{15}
                \end{pmatrix} \\
                \begin{pmatrix}
                    A_{15} & 2A_{30} \\
                    A_{30} &  A_{15}
                \end{pmatrix} & \begin{pmatrix}
                    A_5    & 2A_{10} \\
                    A_{10} &  A_5
                \end{pmatrix}
            \end{pmatrix} \\
            \begin{pmatrix}
                \begin{pmatrix}
                    A_5    & 2A_{10} \\
                    A_{10} &  A_5
                \end{pmatrix} & 3\begin{pmatrix}
                    A_{15} & 2A_{30} \\
                    A_{30} &  A_{15}
                \end{pmatrix} \\
                \begin{pmatrix}
                    A_{15} & 2A_{30} \\
                    A_{30} &  A_{15}
                \end{pmatrix} & \begin{pmatrix}
                    A_5    & 2A_{10} \\
                    A_{10} &  A_5
                \end{pmatrix}
            \end{pmatrix} & \begin{pmatrix}
                \begin{pmatrix}
                    A_1    & 2A_2 \\
                    A_2    &  A_1
                \end{pmatrix} & 3\begin{pmatrix}
                    A_3    & 2A_6 \\
                    A_6    &  A_3
                \end{pmatrix} \\
                \begin{pmatrix}
                    A_3    & 2A_6 \\
                    A_6    &  A_3
                \end{pmatrix} & \begin{pmatrix}
                    A_1    & 2A_2 \\
                    A_2    &  A_1
                \end{pmatrix}
            \end{pmatrix}
        \end{pmatrix}\begin{pmatrix}
            \begin{pmatrix}
                \begin{pmatrix}
                    \vec{v}_1 \\
                    \vec{v}_2
                \end{pmatrix} \\
                \begin{pmatrix}
                    \vec{v}_3 \\
                    \vec{v}_6
                \end{pmatrix}
            \end{pmatrix} \\
            \begin{pmatrix}
                \begin{pmatrix}
                    \vec{v}_5 \\
                    \vec{v}_{10}
                \end{pmatrix} \\
                \begin{pmatrix}
                    \vec{v}_{15} \\
                    \vec{v}_{30}
                \end{pmatrix}
            \end{pmatrix}
        \end{pmatrix} \\
        &= \begin{pmatrix}
            A_1    & 2A_2    & 3A_3    & 6A_6    & 5A_5    & 10A_{10} & 15A_{15} & 30A_{30} \\
            A_2    &  A_1    & 3A_6    & 3A_3    & 5A_{10} &  5A_5    & 15A_{30} & 15A_{15} \\
            A_3    & 2A_6    &  A_1    & 2A_2    & 5A_{15} & 10A_{30} &  5A_5    & 10A_{10} \\
            A_6    &  A_3    &  A_2    &  A_1    & 5A_{30} &  5A_{15} &  5A_{10} &  5A_5 \\
            A_5    & 2A_{10} & 3A_{15} & 6A_{30} & A_1     &  2A_2    &  3A_3    &  6A_6 \\
            A_{10} &  A_5    & 3A_{30} & 3A_{15} & A_2     &   A_1    &  3A_6    &  3A_3 \\
            A_{15} & 2A_{30} &  A_5    & 2A_{10} & A_3     &  2A_6    &   A_1    &  2A_2 \\
            A_{30} &  A_{15} &  A_{10} &  A_5    & A_6     &   A_3    &   A_2    &  A_1
        \end{pmatrix}\begin{pmatrix}
            \vec{v}_1 \\
            \vec{v}_2 \\
            \vec{v}_3 \\
            \vec{v}_6 \\
            \vec{v}_5 \\
            \vec{v}_{10} \\
            \vec{v}_{15} \\
            \vec{v}_{30}
        \end{pmatrix} \\
        &\Updownarrow \quad \text{(reordering $\sqrt{6} \leftrightarrow \sqrt{5}$)} \\
        &= \begin{pmatrix}
            A_1    & 2A_2    & 3A_3    & 5A_5    & 6A_6    & 10A_{10} & 15A_{15} & 30A_{30} \\
            A_2    &  A_1    & 3A_6    & 5A_{10} & 3A_3    &  5A_5    & 15A_{30} & 15A_{15} \\
            A_3    & 2A_6    &  A_1    & 5A_{15} & 2A_2    & 10A_{30} &  5A_5    & 10A_{10} \\
            A_5    & 2A_{10} & 3A_{15} &  A_1    & 6A_{30} &  2A_2    &  3A_3    &  6A_6 \\
            A_6    &  A_3    &  A_2    & 5A_{30} &  A_1    &  5A_{15} &  5A_{10} &  5A_5 \\
            A_{10} &  A_5    & 3A_{30} &  A_2    & 3A_{15} &   A_1    &  3A_6    &  3A_3 \\
            A_{15} & 2A_{30} &  A_5    &  A_3    & 2A_{10} &  2A_6    &   A_1    &  2A_2 \\
            A_{30} &  A_{15} &  A_{10} &  A_6    &  A_5    &   A_3    &   A_2    &  A_1
        \end{pmatrix}\begin{pmatrix}
            \vec{v}_1 \\
            \vec{v}_2 \\
            \vec{v}_3 \\
            \vec{v}_5 \\
            \vec{v}_6 \\
            \vec{v}_{10} \\
            \vec{v}_{15} \\
            \vec{v}_{30}
        \end{pmatrix} \\
    \end{aligned}
$$
"""



from math import lcm
import numpy as np
from numpy.typing import ArrayLike, NDArray
import flint
from radicalfield import Fraction, QuadraticElement235



__all__ = (
    'decompose', 'recompose', 'integerise_rows',
    'nullspace'
)



_ATTRIBUTES: tuple[str, ...] = ('a', 'b2', 'b3', 'b5', 'b6', 'b10', 'b15', 'b30')

def _splitQE235(A: NDArray[object]) -> list[NDArray[object]]:
    A = np.asarray(A)
    return [np.vectorize(lambda q: Fraction(getattr(q, c)), otypes=[object])(A) for c in _ATTRIBUTES]

def decompose(M: ArrayLike) -> NDArray:
    """For matrices and vectors."""
    M = np.asarray(M)
    if M.ndim not in {1, 2}:
        raise ValueError('M must be one or two dimensional')
    if not all(isinstance(q, QuadraticElement235) for q in M.flat):
        raise ValueError('all elements must be radicalfield.QuadraticElement235s')
    
    A, B2, B3, B5, B6, B10, B15, B30 = _splitQE235(M)
    if M.ndim == 1:
        return np.concatenate([A, B2, B3, B5, B6, B10, B15, B30])
    else:
        return np.block([[A,   2*B2,  3*B3, 5*B5,  6*B6, 10*B10, 15*B15, 30*B30],
                         [B2,    A,   3*B6, 5*B10, 3*B3,  5*B5,  15*B30, 15*B15],
                         [B3,  2*B6,    A,  5*B15, 2*B2, 10*B30,  5*B5,  10*B10],
                         [B5,  2*B10, 3*B15,  A,   6*B30, 2*B2,   3*B3,   6*B6],
                         [B6,    B3,    B2, 5*B30,   A,   5*B15,  5*B10,  5*B5],
                         [B10,   B5,  3*B30,  B2,  3*B15,   A,    3*B6,   3*B3],
                         [B15, 2*B30,   B5,   B3,  2*B10, 2*B6,     A,    2*B2],
                         [B30,   B15,   B10,  B6,    B5,    B3,     B2,     A]])

def recompose(M: ArrayLike) -> NDArray:
    r"""For vectors & matrix columns.
    
    $$
        \begin{pmatrix}
            \vec{v}_1 \\
            \vec{v}_2 \\
            \vec{v}_3 \\
            \vec{v}_5 \\
            \vec{v}_6 \\
            \vec{v}_{10} \\
            \vec{v}_{15} \\
            \vec{v}_{30}
        \end{pmatrix} \mapsto \vec{v}_1+\vec{v}_2\sqrt{2}+\vec{v}_3\sqrt{3}+\vec{v}_5\sqrt{5}+\vec{v}_6\sqrt{6}+\vec{v}_{10}\sqrt{10}+\vec{v}_{15}\sqrt{15}+\vec{v}_{30}\sqrt{30}
    $$
    """
    M = np.asarray(M)
    if M.ndim not in {1, 2}:
        raise ValueError()
    N = M.shape[0]
    if not N % 8 == 0:
        raise ValueError('first axis must be a multiple of 8')
    
    return np.vectorize(QuadraticElement235, otypes=[object])(*M.reshape(8, -1, *M.shape[1:]))

def integerise_rows(A: NDArray) -> NDArray:
    """In place."""
    if not all(isinstance(a, Fraction) for a in A.flat):
        raise ValueError()
    
    for i in range(A.shape[0]):
        l = lcm(*(q.denominator for q in A[i,:]))
        A[i,:] = [int(q*l) for q in A[i,:]]
    return A


def nullspace(A: ArrayLike) -> NDArray:
    r"""Return a basis of the nullspace (kernel) of a `QuadraticElement235` matrix.
    
    $$
        K \quad AK=0 \qquad \mathbb{K}^{M\times N}\to\mathbb{K}^{N\times(N-R)} \quad \operatorname{rank}A=R
    $$
    
    The same canonical basis as [`linalg.nullspace`][linalg.rank.nullspace]:
    the columns read off the reduced row echelon form, the free entries set
    to one.
    
    Decomposes $A$ into the rational $8M\times8N$ matrix $B$
    ([`decompose`][cq.numeric.qe235ker.decompose]), reorders its columns
    entry major (the eight coefficients of every entry adjacent), reduces it
    exactly with FLINTs rational reduced row echelon form, reads the kernel
    off and recomposes ([`recompose`][cq.numeric.qe235ker.recompose]).
    
    Entry major the eight columns of an entry of $\vec{v}$ span the
    $\mathbb{K}$-line $A_{:,n}\mathbb{K}$, which either lies in the
    $\mathbb{K}$-span of the earlier columns or meets it only in $0$. So the
    pivot and free columns come in whole blocks of eight, and the rational
    kernel vector with the first coordinate of a free block set to one (and
    all other free coordinates zero) is exactly the canonical kernel vector
    over $\mathbb{K}$ with that entry set to one.
    
    Parameters
    ----------
    A : numpy.typing.ArrayLike
        Matrix of `QuadraticElement235`.
    
    Returns
    -------
    numpy.typing.NDArray
        Nullspace basis, the basis vectors are the **columns**.
    """
    A = np.asarray(A)
    if A.ndim != 2:
        raise ValueError('A must be two dimensional')
    N = A.shape[1]
    
    #component major column c*N+n -> entry major 8*n+c
    perm = np.arange(8*N).reshape(8, N).T.reshape(-1)
    B = decompose(A)[:, perm]
    R, rank = flint.fmpq_mat([[flint.fmpq(q.numerator, q.denominator) for q in row]
                              for row in B]).rref()
    
    #pivot of every nonzero row, the free columns in whole blocks of eight
    piv = [next(j for j in range(8*N) if R[i, j]) for i in range(rank)]
    pivset = set(piv)
    free = [j for j in range(0, 8*N, 8) if j not in pivset]
    
    K = np.full((8*N, len(free)), Fraction(0), dtype=object)
    for k, j in enumerate(free):
        K[j, k] = Fraction(1)
        for i, p in enumerate(piv):
            x = R[i, j]
            K[p, k] = -Fraction(int(x.p), int(x.q))
    
    #entry major rows back to component major, recompose
    Kc = np.empty_like(K)
    Kc[perm] = K
    return recompose(Kc) if free else np.empty((N, 0), dtype=object)
