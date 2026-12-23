"""Selecting an ensemble when the degree is too low. Used by selection_test.ipynb.

Densities are vectors c with n(x)=pi^(-1/4)*sum_j c_j*h_j(sqrt(2)*x), so distances of c are L2 distances of n.
Ensembles are complex vectors u=phi_1+i*phi_2 in the Hermite function basis.
"""

from functools import cache
from itertools import product
import numpy as np
from numpy.polynomial.hermite import hermgauss, hermroots
from scipy.optimize import least_squares
from scipy.special import expit, gammaln, xlogy
from cq.numeric import T_matrix, hermfder, hermfkin, rand_ortho_pair


#Hermite functions
def hermp(D, x):
    """Return h_0(x)*e^(x^2/2), ..., h_D(x)*e^(x^2/2) as rows."""
    p = np.empty((D+1, len(x)))
    p[0] = np.pi**(-1/4)
    if D >= 1:
        p[1] = np.sqrt(2) * x * p[0]
    for j in range(1, D):
        p[j+1] = np.sqrt(2/(j+1))*x*p[j] - np.sqrt(j/(j+1))*p[j-1]
    return p

@cache
def product_table(D):
    """Return K with c_m = sum_ij rho_ij*K_ijm (Even Better Product, by exact quadrature)."""
    t, w = hermgauss(2*D+1)
    p = hermp(D, t/np.sqrt(2))
    return np.pi**(1/4) * np.einsum('t,it,jt,mt->ijm', w, p, p, hermp(2*D, t))

def zeros(u):
    j = np.arange(u.shape[-1])
    return hermroots(u * np.exp(-(j*np.log(2)+gammaln(j+1))/2))

def from_zeros(z):
    """Return the ensembles (rows) whose polynomials have the zeros z (rows)."""
    D = z.shape[-1]
    x, w = hermgauss(D+1)
    u = (w * np.prod((x[:, np.newaxis]-z[..., np.newaxis, :])/2, axis=-1)) @ hermp(D, x).T
    return u * np.sqrt(2) / np.linalg.norm(u, axis=-1, keepdims=True)


#ensembles
def pair(u):
    return np.stack((u.real, u.imag), axis=-1)

def density(u, length=None):
    c = np.einsum('...i,...j,ijm->...m', u.conj(), u, product_table(u.shape[-1]-1), optimize=True).real
    return c if length is None else pad(c, length)

def pad(c, length):
    return np.concatenate((c, np.zeros(c.shape[:-1]+(length-c.shape[-1],))), axis=-1)

def kinetic(u):
    return hermfkin(u).real

def rho(u):
    return np.einsum('...i,...j->...ij', u, u.conj()).real

def loewdin(u):
    """Symmetric Gram-Schmidt: closest orthonormal pair."""
    U, _, Vt = np.linalg.svd(pair(u), full_matrices=False)
    M = U @ Vt
    return M[..., 0] + 1j*M[..., 1]

def natural_orbitals(R):
    """Return the two most occupied orbitals of a density matrix."""
    V = np.linalg.eigh(R)[1]
    return V[:, -1] + 1j*V[:, -2]


#candidates
def closest_density(c, D, starts, rng):
    """Return an ensemble (not orthonormal, N=2) with the density of degree D closest to c."""
    t, w = hermgauss(2*D+1)
    B, s = hermp(D, t/np.sqrt(2)).T, np.sqrt(w)
    k = min(len(c), 2*D+1)
    target = s * (c[:k] @ hermp(2*D, t)[:k])
    def residual(y):
        M = y.reshape(-1, 2)
        return np.append(np.pi**(1/4)*s*np.sum((B@M)**2, axis=1)-target, 30*(y@y-2))
    def jacobian(y):
        M = y.reshape(-1, 2)
        J = 2*np.pi**(1/4)*s[:, np.newaxis, np.newaxis] * B[:, :, np.newaxis] * (B@M)[:, np.newaxis, :]
        return np.append(J.reshape(len(s), -1), [60*y], axis=0)
    starts = [pair(u) for u in starts] + [rng.normal(size=(D+1, 2))/np.sqrt(D+1) for _ in range(3)]
    fits = [least_squares(residual, M.ravel(), jacobian, method='lm', xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=600) for M in starts]
    M = min(fits, key=lambda r: r.cost).x.reshape(-1, 2)
    return (M[:, 0]+1j*M[:, 1]) * np.sqrt(2)/np.linalg.norm(M)

def exact_factor(c):
    """Return an ensemble with exactly the density c."""
    z = zeros(c) / np.sqrt(2)
    return from_zeros(z[np.argsort(-z.imag)][:len(z)//2])

def flips(u):
    z = zeros(u)
    eps = np.array([(1, *e) for e in product((1, -1), repeat=len(z)-1)])
    return from_zeros(z.real + 1j*eps*np.abs(z.imag))


#scores, all between 0 (perfect) and 1
X = np.linspace(-9, 9, 721)

@cache
def basis(D):
    return hermp(D, X) * np.exp(-X**2/2)

def score_pauli(u):
    """|int r^2|/2, the occupations are 1 plus/minus this."""
    return np.abs(np.sum(u**2, axis=-1)) / 2

def score_schroedinger(u):
    """How far is (n*alpha')' from eps*n*sin(2(alpha-c)), for the best eps and c?

    Weighted with 1/n this is the residual of both Schroedinger equations for the best potential and energies."""
    D = u.shape[-1]-1
    r, rpp = u @ basis(D), hermfder(hermfder(u)) @ basis(D+2)
    w = 1 / np.sqrt(np.abs(r)**2+1e-14)
    a, b, c = (r.conj()*rpp).imag*w, (r**2).real*w, (r**2).imag*w
    ab, ac, bb, bc, cc, aa = (np.sum(f*g, axis=-1) for f, g in ((a, b), (a, c), (b, b), (b, c), (c, c), (a, a)))
    explained = (ab**2*cc - 2*ab*ac*bc + ac**2*bb) / (bb*cc-bc**2+1e-300)
    return np.sqrt(np.clip(1-explained/(aa+1e-300), 0, 1))

def score_nodes(u):
    """Zero if the Wronskian n*alpha' never changes its sign, as for the two lowest states."""
    D = u.shape[-1]-1
    W = ((u @ basis(D)).conj() * (hermfder(u) @ basis(D+1))).imag
    return 1 - np.abs(np.sum(W, axis=-1)) / (np.sum(np.abs(W), axis=-1)+1e-300)


#potential search
def occupations(e, tau):
    lo, hi = e[0]-60*tau, e[-1]+60*tau
    for _ in range(55):
        mu = (lo+hi)/2
        lo, hi = (mu, hi) if np.sum(expit((mu-e)/tau)) < 2 else (lo, mu)
    return expit((mu-e)/tau)

def potential_step(c, D, gamma, v, tau=1e-3):
    """Maximise E[v]-v*c-gamma/2*|v|^2 with Newton's method.

    E[v] is the sum of the two lowest eigenvalues of T+V, V_ij = sum_m v_m*K_ijm.
    Equivalent to minimising <T>+dist^2/(2*gamma). tau keeps E smooth when levels touch."""
    K, T0 = product_table(D), T_matrix(D)
    c = pad(c, max(len(c), 2*D+1))[:2*D+1]
    def evaluate(v):
        e, P = np.linalg.eigh(T0 + K@v)
        f = occupations(e, tau)
        return e, P, f, f@e + tau*np.sum(xlogy(f, f)+xlogy(1-f, 1-f)) - v@c - gamma/2*(v@v)
    e, P, f, F = evaluate(v)
    for _ in range(60):
        A = np.einsum('ik,ja,ijm->kam', P, P, K, optimize=True)
        d = np.einsum('kkm->km', A)
        gradient = f@d - c - gamma*v
        de, fp = e[:, np.newaxis]-e, f*(1-f)/tau
        near = np.abs(de) < 1e-7
        w = np.where(near, (fp[:, np.newaxis]+fp)/2, -(f[:, np.newaxis]-f)/np.where(near, 1, de))
        H = np.einsum('kam,ka,kal->ml', A, w, A, optimize=True) + gamma*np.eye(len(v))
        if np.sum(fp) > 1e-12:
            H -= np.outer(fp@d, fp@d) / np.sum(fp)
        step = np.linalg.solve(H + 1e-13*np.trace(H)*np.eye(len(v)), gradient)
        if abs(gradient@step) < 1e-15*max(1, abs(F)):
            break
        for t in 2.0**-np.arange(25):
            new = evaluate(v+t*step)
            if new[3] >= F + 1e-4*t*(gradient@step) - 4e-16*max(1, abs(F)):
                break
        else:
            break
        v, (e, P, f, F) = v+t*step, new
    R = (P*f) @ P.T
    return v, P[:, 0]+1j*P[:, 1], np.sum(R*T0), np.linalg.norm(np.einsum('ij,ijm->m', R, K)-c)

def potential_search(c, D, kappa=10):
    """Return ensemble, kinetic energy, distance, gamma and v.

    Lower gamma until the density is only kappa times worse than the best possible one."""
    v, tail, path = np.zeros(2*D+1), np.linalg.norm(c[2*D+1:]), []
    for gamma in 10.0**np.arange(0, -8.1, -0.5):
        v, u, T, d = potential_step(c, D, gamma, v)
        path.append((u, T, np.hypot(d, tail), gamma, v))
    best = min(p[2] for p in path)
    return next(p for p in path if p[2] <= kappa*best)

def slide(u, c, gamma):
    """Slide from the ensemble u downhill to the next minimum of <T>+dist^2/(2*gamma)."""
    k = max(len(c), 2*len(u)-1)
    def residual(y):
        q = loewdin(y[::2]+1j*y[1::2])
        return np.concatenate(((density(q, k)-pad(c, k))/np.sqrt(gamma), pair(hermfder(q)).ravel()))
    r = least_squares(residual, pair(u).ravel(), xtol=1e-12, ftol=1e-12, gtol=1e-12, max_nfev=300)
    return loewdin(r.x[::2]+1j*r.x[1::2])


#targets
def target(kind, seed, D=10):
    """Return a random orthonormal pair of degree D."""
    if kind in {'uniform', 'damped'}:
        np.random.seed(seed)
        v, w = rand_ortho_pair(D+1)
        return v+1j*w if kind == 'uniform' else loewdin((v+1j*w)*0.6**np.arange(D+1))
    #the two lowest states of a random potential: tilted oscillator + three bumps
    rng = np.random.default_rng(seed)
    x, w = hermgauss(100)
    V = rng.uniform(0.6, 1.3)**2 * (x-rng.uniform(-0.7, 0.7))**2 / 2
    for _ in range(3):
        V += 1.5*rng.normal() * np.exp(-(x-rng.uniform(-2, 2))**2/(2*rng.uniform(0.4, 1)**2))
    p = hermp(D, x)
    P = np.linalg.eigh(T_matrix(D) + (p*w*V)@p.T)[1]
    return P[:, 0] + 1j*P[:, 1]


#all strategies
def strategies(u, D, start, rng, slides=False):
    """Return {name: T} for the density of u, fitted in degree D, and the start for the next degree."""
    c = density(u)
    k = max(len(c), 2*D+1)
    if len(c) == 2*D+1:
        q = exact_factor(c)
    else:
        q = closest_density(c, D, [] if start is None else [pad(start, D+1)+s*rng.normal(size=D+1) for s in (1e-3, 3e-2)], rng)
    v = flips(q)
    A, S, G = score_pauli(v), score_schroedinger(v), score_nodes(v)
    L = loewdin(v)
    T, dist, SL = kinetic(L), np.linalg.norm(density(L, k)-pad(c, k), axis=-1), score_schroedinger(L)
    AS = np.hypot(A, S)
    weights = np.exp(-(AS**2-np.min(AS)**2)/(2*np.min(AS)**2+1e-300))
    truth = np.zeros((max(D+1, len(u)),)*2)
    truth[:len(u), :len(u)] = rho(u)
    off = np.linalg.norm(rho(L)-truth[:D+1, :D+1], axis=(1, 2))
    p = potential_search(c, D)
    r = {
        'A': T[np.argmin(A)],
        'S': T[np.argmin(S)],
        'sqrt(A^2+S^2)': T[np.argmin(AS)],
        'sqrt(A^2+S^2), not renormalised': kinetic(v[np.argmin(AS)]),
        'A*S': T[np.argmin(A*S)],
        'sqrt(A^2+S^2+nodes^2)': T[np.argmin(np.hypot(AS, G))],
        'renormalise, then sqrt(dist^2+S^2)': T[np.argmin(np.hypot(dist/np.linalg.norm(c), SL))],
        'renormalise, then lowest T of the good fits': np.min(T[dist <= 5*np.min(dist)+1e-9]),
        'fuse all equally': kinetic(natural_orbitals(np.mean(rho(v), axis=0))),
        'fuse weighted by sqrt(A^2+S^2)': kinetic(natural_orbitals(np.einsum('a,aij->ij', weights/np.sum(weights), rho(v)))),
        'potential search': p[1],
        'exact flip if there is one, else potential search': T[np.argmin(A)] if len(c) == 2*D+1 and np.min(A) < 1e-6 else p[1],
        'reference: best flip': T[np.argmin(off)],
        'reference: truth cut to degree D': kinetic(loewdin(u[:D+1])),
    }
    if slides:
        r['sqrt(A^2+S^2), then slide'] = kinetic(slide(L[np.argmin(AS)], c, p[3]))
    return r, q

def run(kind, seed, D_true=10, D_max=10, slides=False):
    """Return {(name, D): T/T_true}."""
    u, rng, q, out = target(kind, seed, D_true), np.random.default_rng(seed), None, {}
    for D in range(2, D_max+1):
        r, q = strategies(u, D, q, rng, slides)
        out |= {(name, D): T/kinetic(u) for name, T in r.items()}
    return out

def run_potential(kind, seed, D_true, D_max):
    u = target(kind, seed, D_true)
    return {D: potential_search(density(u), D)[1]/kinetic(u) for D in range(2, D_max+1)}
