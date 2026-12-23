"""Samplers for degree 3: densities ON the splitting locus Z, and densities AWAY from it.

- `sample_split`: exact pairs P ≠ Q with g(P) = g(Q) and T_P ≠ T_Q.
- `sample_away_from_split`: Haar-uniform densities at distance ≥ delta
  from every density with a second (real OR complex) partner of the same g.
"""

import numpy as np
from numpy.typing import ArrayLike, NDArray

from cq.numeric import rho_to_g, rho_to_T



D = 3
N = D + 1

def _kernel_basis() -> NDArray:
    """Orthonormal basis (3, N, N) of ker g in Sym(N)."""
    E = []
    for i in range(N):
        for j in range(i, N):
            e = np.zeros((N, N))
            e[i, j] = e[j, i] = 1 if i == j else 1/np.sqrt(2)
            E.append(e)
    E = np.array(E)
    _, s, Vt = np.linalg.svd(rho_to_g(E).T)
    K = np.tensordot(Vt[(s > 1e-12).sum():], E, 1)
    assert K.shape[0] == 3 and np.allclose(np.trace(K, axis1=1, axis2=2), 0)
    return K

_K = _kernel_basis()

def _cone_direction(rng) -> NDArray|None:
    """Δ̂ ∈ ker g with tr Δ̂³ = 0 and spectral norm 1 (tr Δ̂ = 0 holds on all of ker g)."""
    x = rng.normal(size=3)
    x[1:] /= np.linalg.norm(x[1:])
    #tr((u K0 + x1 K1 + x2 K2)^3) is a cubic in u: interpolate it exactly from 4 points
    us = np.array([-1.0, 0.0, 1.0, 2.0])
    vals = [np.trace(np.linalg.matrix_power(u*_K[0] + x[1]*_K[1] + x[2]*_K[2], 3))
            for u in us]
    roots = np.roots(np.polyfit(us, vals, 3))
    roots = roots[np.abs(roots.imag) < 1e-9].real
    if len(roots) == 0:
        return None
    x[0] = rng.choice(roots)
    Delta = np.tensordot(x, _K, 1)
    return Delta / np.abs(np.linalg.eigvalsh(Delta)).max()

def _halmos_pair(Delta: NDArray, signs) -> tuple[NDArray, NDArray]:
    """Rank-2 projectors P, Q with P - Q = Delta (spectrum ±a, ±b, ‖Delta‖ ≤ 1)."""
    lam, V = np.linalg.eigh(Delta)                  # -b, -a, +a, +b
    S = np.zeros((N, N))
    for (i, j), sg in zip(((0, 3), (1, 2)), signs):
        s = sg * np.sqrt(max(0.0, 1 - lam[j]**2))
        S += s * (np.outer(V[:, i], V[:, j]) + np.outer(V[:, j], V[:, i]))
    return (np.eye(N) + S + Delta)/2, (np.eye(N) + S - Delta)/2

def sample_split(n: int, rng=None, t_min: float = 0.05) \
        -> tuple[NDArray, NDArray, NDArray, NDArray]:
    r"""Densities with two kinetic energies.

    Returns `P, Q, T_P, T_Q`; `P, Q` of shape `(n, N, N)` are rank-2 projectors
    with `rho_to_g(P) == rho_to_g(Q)` but `T_P != T_Q`.

    `P - Q = t Δ̂` with `Δ̂` on the cone `tr Δ̂³ = 0` in `ker g` and
    `t ~ U(t_min, 1)`; `t_min > 0` keeps the two energies apart.
    """
    rng = np.random.default_rng(rng)
    P, Q = np.empty((2, n, N, N))
    k = 0
    while k < n:
        Delta = _cone_direction(rng)
        if Delta is None:
            continue
        Delta *= rng.uniform(t_min, 1)
        P[k], Q[k] = _halmos_pair(Delta, rng.choice([-1, 1], 2))
        k += 1
    return P, Q, rho_to_T(P), rho_to_T(Q)



def _unit_directions(z: NDArray) -> NDArray:
    """R^4 → unit vectors in C^3 modulo phase (a chart of CP^2)."""
    th, ph, al, be = np.moveaxis(z, -1, 0)
    return np.stack([np.cos(th) + 0j,
                     np.sin(th)*np.cos(ph)*np.exp(1j*al),
                     np.sin(th)*np.sin(ph)*np.exp(1j*be)], -1)

def _bound_sq(rho: NDArray, y: NDArray) -> NDArray:
    r"""`(‖L‖² − |⟨A,L⟩|²/‖A‖²)/4` for every density × direction, shape `(n, m)`."""
    Dh = np.tensordot(y, _K, 1)                              # (m, N, N) complex, ‖Dh‖_F = 1
    A = Dh @ Dh
    L = Dh[None] - rho[:, None] @ Dh[None] - Dh[None] @ rho[:, None]
    AL = np.einsum('mij,nmij->nm', A.conj(), L)
    AA = np.einsum('mij,mij->m', A.conj(), A).real
    LL = np.einsum('nmij,nmij->nm', L.conj(), L).real
    return np.maximum(LL - np.abs(AL)**2/np.maximum(AA, 1e-300), 0)/4

def _real_chart(n: int) -> NDArray:
    """Fibonacci grid of real unit directions on S², in the CP² chart of `_unit_directions`."""
    k = np.arange(n) + 0.5
    y0 = 1 - k/n                                              # hemisphere y0 > 0 (y ~ -y)
    r, a = np.sqrt(1 - y0**2), np.pi*(1 + 5**0.5)*k
    y1, y2 = r*np.cos(a), r*np.sin(a)
    return np.stack([np.arccos(y0), np.arctan2(np.abs(y2), np.abs(y1)),
                     np.where(y1 < 0, np.pi, 0), np.where(y2 < 0, np.pi, 0)], -1)

def _residual(rho: NDArray, z: NDArray) -> NDArray:
    """Real residual vector `(L − ⟨A,L⟩A/‖A‖²)/2` of density `rho[i]` at chart point `z[i]`."""
    Dh = np.einsum('nk,kij->nij', _unit_directions(z), _K)
    A = Dh @ Dh
    L = Dh - rho @ Dh - Dh @ rho
    c = np.einsum('nij,nij->n', A.conj(), L) / np.einsum('nij,nij->n', A.conj(), A).real
    R = (L - c[:, None, None]*A).reshape(len(z), -1) / 2
    return np.concatenate([R.real, R.imag], axis=1)

def split_distance_bound(rho: ArrayLike, n_dirs: int = 1000, n_real: int = 2000, n_starts: int = 16,
        n_iter: int = 60, batch: int = 64, rng=0) -> NDArray:
    r"""Lower bound on the distance from `rho` to the double-point locus.
    
    A density `P` has a partner (real or complex) with the same g iff
    $$
        F_P(\Delta) = \Delta^2 - P\Delta - \Delta P + \Delta = 0
        \quad\text{for some } 0 \ne \Delta \in \ker g \otimes \mathbb{C}
    $$
    (then `Q = P − Δ` is a projector with trace 2 and the same g). If `P' = P + E`
    has partner `Δ'`, then `F_P(Δ') = EΔ' + Δ'E`, hence
    $$
        \|E\| \ge m(P) := \min_{\Delta \ne 0} \frac{\|F_P(\Delta)\|_F}{2\|\Delta\|_F}.
    $$
    With `Δ = z Δ̂`, `‖Δ̂‖_F = 1`, the minimum over `z ∈ ℂ` is closed form
    (complex least squares), leaving a minimisation over directions `Δ̂ ∈ CP²`
    (4 real parameters): coarse search over `n_dirs` random complex directions
    plus a Fibonacci grid of `n_real` real ones (real partners have real Δ), then the
    `n_starts` best are refined by a batched Levenberg–Marquardt.
    The bound is exact if that finds the global minimum; the multistart makes
    misses unlikely but, being a numerical search, it is not a proof.
    
    Zero exactly on the double-point locus: the real splitting set, the points
    whose partner is complex (where all four Cramer picks collapse too), and
    the closure where P and Q merge. Bounds the operator and the Frobenius distance.
    """
    rng = np.random.default_rng(rng)
    rho = np.asarray(rho, dtype=np.float64)
    single = rho.ndim == 2
    rho = rho[None] if single else rho
    Z0 = np.concatenate([rng.uniform(0, 2*np.pi, (n_dirs, 4)), _real_chart(n_real)])
    out = np.empty(len(rho))
    for k in range(0, len(rho), batch):
        R = rho[k:k+batch]
        n = len(R)
        #coarse: n_starts best directions per density
        B = _bound_sq(R, _unit_directions(Z0))
        idx = np.argsort(B, axis=1)[:, :n_starts]
        z = Z0[idx].reshape(-1, 4)                           # (n*n_starts, 4)
        f = np.take_along_axis(B, idx, 1).ravel()
        Rr = np.repeat(R, n_starts, axis=0)
        #Levenberg-Marquardt on the residual vector, all starts at once
        r = _residual(Rr, z)
        f = (r**2).sum(1)
        lam = np.full(len(z), 1e-3)
        for _ in range(n_iter):
            h = 1e-7
            J = np.stack([(_residual(Rr, z + h*e) - r)/h for e in np.eye(4)], -1)
            JtJ = J.transpose(0, 2, 1) @ J
            g = np.einsum('nki,nk->ni', J, r)
            H = JtJ + lam[:, None, None]*(np.eye(4) + np.eye(4)*np.diagonal(JtJ, 0, 1, 2)[:, None, :])
            step = -np.linalg.solve(H, g[..., None])[..., 0]
            rn = _residual(Rr, z + step)
            fn = (rn**2).sum(1)
            better = fn < f
            z[better], r[better], f[better] = (z + step)[better], rn[better], fn[better]
            lam = np.where(better, lam/3, lam*4)
            if np.all(lam > 1e12) or f.max() < 1e-30:
                break
        out[k:k+n] = np.sqrt(f.reshape(n, n_starts).min(1))
    return out[0] if single else out

def sample_away_from_split(n: int, delta: float, rng=None) \
        -> tuple[NDArray, NDArray, NDArray]:
    r"""Haar-uniform densities at distance ≥ `delta` from the double-point locus.
    
    Returns `rho, T, m` with `m` the lower bound of each sample's
    distance (see `split_distance_bound`): every returned density lies at least
    `delta` away from any density with a real or complex partner of the same g.
    Rejection sampling from the Haar measure on Gr(2, N).
    """
    rng = np.random.default_rng(rng)
    rho, d = [], []
    while sum(map(len, rho)) < n:
        V, _ = np.linalg.qr(rng.normal(size=(n, N, 2)))      # Haar on Gr(2, N)
        r = V @ np.swapaxes(V, -1, -2)
        dr = split_distance_bound(r)
        rho.append(r[dr >= delta]); d.append(dr[dr >= delta])
    rho, d = np.concatenate(rho)[:n], np.concatenate(d)[:n]
    return rho, rho_to_T(rho), d
