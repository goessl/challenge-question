"""Nullspace over $\\mathbb{Q}(\\sqrt{2},\\sqrt{3},\\sqrt{5})$: directly vs decomposed to $\\mathbb{Q}$ vs to $\\mathbb{Z}$.

- `linalg.nullspace` on the `QuadraticElement235` matrix,
- `linalg.nullspace` on the decomposed rational matrix,
  including decomposition and recomposition,
- `linalg.ref_bareiss` on the decomposed and row scaled integer matrix,
  including decomposition, scaling and recomposition
  (`linalg.nullspace` divides with `/` and would give floats on integers).

The matrices mimic the implicit polynomial fits: all monomials
$x^iy^jt^k$ up to total degree $d$ evaluated at points on $t=xy+x^2$ with
sparse small rational coefficients, square with a nontrivial kernel.

Run from the repository root:

    python benches/bench_nullspace.py [max size]
"""



import sys
import random
from itertools import product
from pathlib import Path
import numpy as np
import perfplot
#benchmark the working tree, not an installed cq
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from radicalfield import Fraction, QuadraticElement235
from linalg import nullspace, ref_bareiss
from cq.numeric import decompose, recompose, integerise_rows



#matrix size -> monomial degree, sizes are binomial(d+3, 3),
#degree 1 (size 4) has a trivial kernel as t = xy + x^2 is quadratic
SIZES: dict[int, int] = {10: 2, 20: 3, 35: 4, 56: 5}

ZERO: QuadraticElement235 = QuadraticElement235(Fraction(0))
ONE: QuadraticElement235 = QuadraticElement235(Fraction(1))



def rand_qe235(rng: random.Random) -> QuadraticElement235:
    """Three nonzero coefficients in [-3, 3] over denominators 1, 2 or 3."""
    c = [Fraction(0)] * 8
    for k in rng.sample(range(8), 3):
        c[k] = Fraction(rng.randint(-3, 3), rng.choice((1, 2, 3)))
    return QuadraticElement235(*c)

def monomial_matrix(N: int, seed: int=235) -> np.ndarray:
    """Square monomial matrix of points on t = x*y + x^2, with a kernel."""
    d = SIZES[N]
    rng = random.Random(seed)
    powers = [p for p in product(range(d+1), repeat=3) if sum(p) <= d]
    rows = []
    for _ in range(N):
        x, y = rand_qe235(rng), rand_qe235(rng)
        t = x*y + x*x
        rows.append([x**i * y**j * t**k for i, j, k in powers])
    return np.array(rows, dtype=object)



def entry_major(N: int) -> np.ndarray:
    """Column permutation component major c*N+n -> entry major 8*n+c.

    Makes the eight rational columns of every entry adjacent, then pivot and
    free columns come in whole blocks and the canonical kernel over the
    extension field can be read off the rational reduced row echelon form.
    """
    return np.arange(8*N).reshape(8, N).T.reshape(-1)

def lift_kernel(K: np.ndarray, N: int) -> np.ndarray:
    """Rational kernel (entry major rows) -> canonical extension field kernel.

    The basis columns belong to the free columns in ascending order and the
    free columns come in whole blocks of eight, so every eighth basis column
    is the one with the first coordinate of a free block set to one: the
    canonical kernel vector over the extension field. Restores the component
    major row order and recomposes.
    """
    Kc = np.empty((8*N, K.shape[1]//8), dtype=object)
    Kc[entry_major(N)] = K[:, ::8]
    return recompose(Kc)



def direct(A: np.ndarray) -> np.ndarray:
    """linalg.nullspace on the QuadraticElement235 matrix."""
    return nullspace(A.copy(), zero=ZERO, one=ONE)

def rational(A: np.ndarray) -> np.ndarray:
    """linalg.nullspace on the decomposed rational matrix."""
    N = A.shape[1]
    B = decompose(A)[:, entry_major(N)]
    K = nullspace(B, zero=Fraction(0), one=Fraction(1))
    return lift_kernel(K, N)

def integer(A: np.ndarray) -> np.ndarray:
    """linalg.ref_bareiss on the decomposed, row scaled integer matrix."""
    N = A.shape[1]
    B = integerise_rows(decompose(A))[:, entry_major(N)]
    piv = ref_bareiss(B, reduced=True)
    pivset = set(piv)
    free = [j for j in range(8*N) if j not in pivset]
    K = np.full((8*N, len(free)), Fraction(0), dtype=object)
    for k, j in enumerate(free):
        K[j, k] = Fraction(1)
        for i, p in enumerate(piv):
            K[p, k] = -Fraction(B[i, j], B[i, p])
    return lift_kernel(K, N)



def equal(a: np.ndarray, b: np.ndarray) -> bool:
    return a.shape == b.shape and all(x == y for x, y in zip(a.flat, b.flat))



if __name__ == '__main__':
    max_size = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    n_range = [N for N in SIZES if N <= max_size]

    out = perfplot.bench(
        setup=monomial_matrix,
        kernels=[direct, rational, integer],
        labels=['linalg.nullspace on QE235',
                'linalg.nullspace on decomposed Q',
                'linalg.ref_bareiss on decomposed Z'],
        n_range=n_range,
        xlabel='matrix size N (N×N over K, 8N×8N over Q/Z)',
        equality_check=equal,
        target_time_per_measurement=0.0, #every kernel once per size, they are slow
    )
    path = Path(__file__).with_name('nullspace.png')
    out.save(path, transparent=False, bbox_inches='tight')
    sys.stdout.reconfigure(encoding='utf-8') #perfplot's table, Windows consoles
    print(out)
    print(f'saved {path}')
