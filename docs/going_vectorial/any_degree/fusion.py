"""Fusing root pairs with complex weights instead of selecting a flip. Used by fusion_test.ipynb.

Densities are sampled on a uniform grid x. Coefficients c mean n(x) = pi^(-1/4)*sum_m c_m*h_m(sqrt(2)*x).
"""

from itertools import product
import numpy as np
from scipy.linalg import eigvals
from scipy.optimize import nnls
from cq.numeric import hermfval, hermfkin, rand_ortho_pair


#density -> root pairs
def hermp(N, x):
    """Return h_0(x)*e^(x^2/2), ..., h_N(x)*e^(x^2/2) as rows."""
    p = np.empty((N+1, len(x)))
    p[0] = np.pi**(-1/4)
    if N >= 1:
        p[1] = np.sqrt(2) * x * p[0]
    for j in range(1, N):
        p[j+1] = np.sqrt(2/(j+1))*x*p[j] - np.sqrt(j/(j+1))*p[j-1]
    return p

def fit(x, y, D):
    """Least squares fit of a density of degree D (Fitting a Density)."""
    A = np.pi**(-1/4) * hermfval(np.eye(2*D+1), np.sqrt(2)*x).T
    return np.linalg.lstsq(A, y)[0]

def hermfroots(f):
    """Return the roots of a Hermite function series.

    As in Fitting a Density, but without dividing by the leading coefficient: X*v = x*B*v.
    So a tiny leading coefficient only sends roots to infinity and leaves the others exact."""
    n = len(f) - 1
    X = np.diag(np.sqrt(np.arange(1, n)/2), +1)
    X, B = X + X.T, np.eye(n)
    X[-1], B[-1, -1] = f[-1]*X[-1] - np.sqrt(n/2)*f[:-1], f[-1]
    with np.errstate(divide='ignore', invalid='ignore'):
        return eigvals(X, B)

def is_density(c):
    """Is the fit positive everywhere?"""
    return c[-1] > 0 and np.all(hermfroots(c).imag != 0)

def density(x, y, D, far=1e-10):
    """Return the density of degree D closest to the samples, and whether the plain fit already was one.

    If the leading coefficient vanishes the degree is lowered, as roots at infinity carry nothing."""
    c = fit(x, y, D)
    while len(c) > 3 and abs(c[-1]) < far*np.max(np.abs(c)):
        c = c[:-2]
    if is_density(c):
        return c, True
    c = nonneg(c)
    while len(c) > 3 and c[-1] < far*np.max(np.abs(c)):
        c = nonneg(c[:-2])
    return c, False

def nonneg(c, tol=1e-14):
    """Return the closest density that is nowhere negative.

    It is c + sum_k mu_k*phi(t_k) with mu_k >= 0, where phi(t) holds the values of all basis polynomials at t.
    The points t_k are added one by one where the density is most negative, until it touches zero there.
    t = tan(theta), so that t = infinity (the leading coefficient) is included."""
    N = len(c) - 1
    def phi(theta):
        p = hermp(N, np.sqrt(2)*np.tan(np.atleast_1d(theta)))
        return p / np.linalg.norm(p, axis=0)
    theta = np.linspace(-np.pi/2, np.pi/2, 4001)[1:-1]
    P, Phi, d = phi(theta), [np.eye(N+1)[N]], c
    for _ in range(300):
        v = d @ P
        i = np.argmin(v)
        lo, hi = theta[max(i-1, 0)], theta[min(i+1, len(theta)-1)]
        for _ in range(50): #golden section
            a, b = lo+0.382*(hi-lo), lo+0.618*(hi-lo)
            lo, hi = (lo, b) if d@phi(a)[:, 0] < d@phi(b)[:, 0] else (a, hi)
        f = phi((lo+hi)/2)[:, 0]
        if min(v[i], d@f, d[N]) > -tol*np.linalg.norm(c):
            break
        A = np.array(Phi + [f]).T
        mu = nnls(A, -c, maxiter=50*A.shape[1])[0]
        Phi, d = [Phi[0]] + [q for q, m in zip(A.T[1:], mu[1:]) if m > 0], c + A@mu
    return d

def rootpairs(c):
    """Return the root pairs a+ib, b >= 0. Two neighbouring real roots are a double root where the density touches zero."""
    z = hermfroots(c) / np.sqrt(2)
    upper, real = z[z.imag > 0], np.sort(z[z.imag == 0].real)
    return np.concatenate((upper, (real[0::2]+real[1::2])/2))


#root pairs -> ensembles
class Fusion:
    """Ensembles r = sqrt(n)*e^(i*alpha) with alpha' = Im sum_j w_j/(x-z_j) = sum_j s_j*l_j + t_j*m_j.

    n is the density with the root pairs z_j = a_j+i*b_j, l_j their Lorentzians and m_j = (x-a_j)/|x-z_j|^2.
    Weights are stored as (s_1, ..., s_D, t_1, ..., q_1, ...). w_j = +-1 are the flips.
    real: only the Lorentzians (t_j = 0). infinity: number of root pairs at infinity, they are alpha' = 1, x, x^2, ... (weights q)."""
    
    def __init__(self, z, x, real=False, infinity=0):
        a, b = z.real[:, np.newaxis], np.abs(z.imag)[:, np.newaxis]
        self.z, self.x, self.dx, self.infinity = z, x, x[1]-x[0], infinity
        q = (x-a)**2 + b**2
        logn = -x**2 + np.sum(np.log(q+1e-300), axis=0)
        n = np.exp(logn - np.max(logn))
        self.n = n = 2 * n / (self.dx*np.sum(n))
        self.TW = self.dx * np.sum(n * (-2*x+np.sum(2*(x-a)/(q+1e-300), axis=0))**2) / 8
        #alpha' and alpha of every weight
        k = b[:, 0] > 1e-6 #a double real root has no m
        j = np.arange(infinity)[:, np.newaxis]
        l = [b/(q+1e-300)] + [((x-a)/(q+1e-300))[k]]*(not real) + [x**j]
        lam = [np.where(b > 0, np.arctan2(x-a, b), np.pi/2*np.sign(x-a))] + [(np.log(q+1e-300)/2)[k]]*(not real) + [x**(j+1)/(j+1)]
        self.l, self.lam = np.concatenate(l), np.concatenate(lam)
        self.L = self.dx * (self.l*n) @ self.l.T
        #whitened weights y: weights = M@y, weights.L.weights = y.y
        w, U = np.linalg.eigh(self.L)
        k = w > 1e-11*w[-1]
        self.M, self.Mi = U[:, k]/np.sqrt(w[k]), (U[:, k]*np.sqrt(w[k])).T
        self.mu = self.lam.T @ self.M
    
    def T(self, s):
        return self.TW + s@self.L@s/2
    
    def complex(self, s):
        """Return the complex weights w_j = s_j+i*t_j of the root pairs."""
        w, k = s[:len(self.z)].astype(complex), np.abs(self.z.imag) > 1e-6
        if len(s) >= len(w)+np.sum(k):
            w[k] += 1j * s[len(w):len(w)+np.sum(k)]
        return w
    
    def orbital(self, s):
        """Return r = phi_1+i*phi_2 on the grid, written out as a product of complex powers of the root factors.

        r = e^(-x^2/2) * prod_j (x-z_j)^((1+w_j)/2) * (x-conj(z_j))^((1-conj(w_j))/2) * e^(i*q(x))"""
        w, z, x = self.complex(s)[:, np.newaxis], (self.z.real+1j*np.abs(self.z.imag))[:, np.newaxis], self.x
        q = s[len(self.l)-self.infinity:]
        logr = -x**2/2 + np.sum((1+w)/2*np.log(x-z) + (1-w.conj())/2*np.log(x-z.conj()), axis=0)
        logr = logr + 1j*sum(c*x**(j+1)/(j+1) for j, c in enumerate(q))
        r = np.exp(logr - np.max(logr.real))
        return r * np.sqrt(2/(self.dx*np.sum(np.abs(r)**2)))
    
    def dalpha(self, s):
        return s @ self.l
    
    def flips(self):
        """Return signs, Pauli defects |A|/2 and kinetic energies of all flips."""
        D = len(self.z)
        eps = np.array([(1, *e) for e in product((1, -1), repeat=D-1)])
        A = np.concatenate([self.dx*np.sum(self.n*np.exp(2j*(e@self.lam[:D])), axis=1) for e in np.array_split(eps, max(1, len(eps)//512))])
        return eps, np.abs(A)/2, self.TW + np.einsum('ej,jk,ek->e', eps, self.L[:D, :D], eps)/2
    
    def weights(self, dalpha):
        """Return the weights whose alpha' is closest to a given one."""
        return np.linalg.lstsq(self.L, self.dx*(self.l*self.n)@dalpha, rcond=1e-11)[0]
    
    def pauli(self, y, hessian=False):
        """Return A = int n*e^(2i*alpha) as (Re, Im), its Jacobian and optionally its Hessians."""
        e = self.dx * self.n * np.exp(2j*(self.mu@y))
        A, J = np.sum(e), 2j*(e@self.mu)
        if not hessian:
            return np.array([A.real, A.imag]), np.array([J.real, J.imag])
        H = -4 * (self.mu.T*e) @ self.mu
        return np.array([A.real, A.imag]), np.array([J.real, J.imag]), H.real, H.imag
    
    def restore(self, y):
        """Return the closest weights that pass the Pauli test (Gauss-Newton)."""
        A, J = self.pauli(y)
        for _ in range(100):
            if np.linalg.norm(A) < 1e-14:
                break
            d, t = -np.linalg.lstsq(J, A, rcond=1e-10)[0], 1
            while t > 1e-6:
                A2, J2 = self.pauli(y+t*d)
                if np.linalg.norm(A2) < (1-t/4)*np.linalg.norm(A):
                    break
                t /= 2
            else:
                break
            y, A, J = y+t*d, A2, J2
        return y, np.linalg.norm(A) < 1e-11
    
    def fuse(self, s):
        """Minimise T = T_W + s.L.s/2 under the Pauli test int n*e^(2i*alpha) = 0, starting from s.

        Newton's method on the surface of valid weights. In whitened weights this is the valid point closest to the origin.
        Returns weights, T, defect and curvature (> 0 for a minimum). T is nan if there are no valid weights."""
        y, valid = self.restore(self.Mi@s)
        if not valid:
            return self.M@y, np.nan, np.linalg.norm(self.pauli(y)[0])/2, np.nan
        k, curvature = len(y), np.nan
        for _ in range(100 if k > 2 else 0):
            A, J, Hr, Hi = self.pauli(y, True)
            m = -np.linalg.lstsq(J.T, y, rcond=1e-12)[0] #Lagrange multipliers
            Z = np.linalg.svd(J)[2][2:].T #directions that keep the Pauli test
            w, V = np.linalg.eigh(Z.T @ (np.eye(k)+m[0]*Hr+m[1]*Hi) @ Z)
            g, curvature = Z.T@y, w[0]
            if np.linalg.norm(g) < 1e-13*max(1, np.linalg.norm(y)) and w[0] > -1e-9:
                break
            if np.linalg.norm(g) < 1e-8 and w[0] < -1e-9: #saddle
                d = 0.1 * Z @ V[:, 0]
            else:
                d = -Z @ (V @ ((V.T@g)/np.maximum(np.abs(w), 1e-3)))
            t = 1
            while t > 1e-10:
                y2, valid = self.restore(y+t*d)
                if valid and y2@y2 < y@y - 1e-4*t*abs(y@d) + (1e-30 if w[0] > 0 else 0):
                    break
                t /= 2
            else:
                break
            y = y2
        s = self.M @ y
        return s, self.T(s), np.linalg.norm(self.pauli(y)[0])/2, curvature


def ascend(x, y, degrees, real=False, infinity=True):
    """Fit the samples y of a density with ascending degree and fuse the root pairs.

    Starts are the explicit construction alpha' = pi*n/2, the result of the previous degree and for few root pairs the flips.
    infinity: root pairs missing to D (density of lower degree) count as pairs at infinity.
    Yields D, T, the Fusion and the weights."""
    X = np.arange(x[0], x[-1]+0.005, 0.01)
    dalpha = None
    for D in degrees:
        c, plain = density(x, y, D)
        z = rootpairs(c)
        F = Fusion(z, X, real, D-len(z) if infinity else 0)
        F.c, F.plain = c, plain
        starts = [F.weights(a) for a in (np.pi*F.n/2, dalpha) if a is not None]
        if len(z) <= 4: #few valid weights, try from all flips
            starts += [np.concatenate((e, np.zeros(len(F.l)-len(z)))) for e in F.flips()[0]]
        s, T, _, _ = min((F.fuse(s) for s in starts), key=lambda r: np.nan_to_num(r[1], nan=np.inf))
        if not np.isnan(T):
            dalpha = F.dalpha(s)
        yield D, T, F, s


def minima(F, starts=30, seed=0, tol=1e-4):
    """Return the kinetic energies of the different minima that random starts reach, and how many starts end in each."""
    rng = np.random.default_rng(seed)
    T = []
    for _ in range(starts):
        y = rng.choice((0.3, 1, 3)) * rng.normal(size=F.M.shape[1])
        _, Tmin, _, curvature = F.fuse(F.M @ y)
        if curvature > 0:
            T.append(Tmin)
    T = np.sort(T)
    groups = np.split(T, np.flatnonzero(np.diff(T) > tol)+1) if len(T) else []
    return np.array([g[0] for g in groups]), np.array([len(g) for g in groups])


#targets
def states(V, X=12, dx=0.04, k=3):
    """Return grid, energies, the k lowest states (rows) and their kinetic energies for the potential V (sinc grid)."""
    x = np.arange(-X, X+dx/2, dx)
    d = np.subtract.outer(np.arange(len(x)), np.arange(len(x)))
    T = np.where(d == 0, np.pi**2/3, 2*(-1.0)**d/np.where(d == 0, 1, d)**2) / (2*dx**2)
    E, P = np.linalg.eigh(T + np.diag(V(x)))
    P = P[:, :k] / np.sqrt(dx)
    return x, E[:k], P.T, dx*np.einsum('ik,ij,jk->k', P, T, P)

def potential(seed):
    """Return a random potential: shifted oscillator with three bumps."""
    rng = np.random.default_rng(seed)
    w, s = rng.uniform(0.8, 1.25), rng.uniform(-0.5, 0.5)
    bumps = [(1.2*rng.normal(), rng.uniform(-2, 2), rng.uniform(0.5, 1.2)) for _ in range(3)]
    return lambda x: w**2*(x-s)**2/2 + sum(a*np.exp(-(x-m)**2/(2*q**2)) for a, m, q in bumps)

def target(kind, seed):
    """Return samples x, y of a density and the kinetic energy of the hidden pair.

    ground: the two lowest states of a random potential. excited: its states 0 and 2. random: random pair of degree 5."""
    if kind == 'random':
        np.random.seed(seed)
        v, w = rand_ortho_pair(6)
        x = np.arange(-12, 12.02, 0.04)
        return x, np.abs((v+1j*w) @ hermfval(np.eye(6), x))**2, hermfkin(v+1j*w).real
    x, _, P, T = states(potential(seed))
    j = 1 if kind == 'ground' else 2
    return x, P[0]**2+P[j]**2, T[0]+T[j]

def run(kind, seed, degrees, real=False, flips=12):
    """Return {D: (T fused, T of the flip with the smallest defect, density error, root pairs)} and the hidden T."""
    x, y, T = target(kind, seed)
    out = {}
    for D, TD, F, s in ascend(x, y, degrees, real):
        Tflip = np.nan
        if len(F.z) <= flips:
            _, A, Tf = F.flips()
            Tflip = Tf[np.argmin(A)]
        out[D] = (TD, Tflip, np.linalg.norm(np.interp(x, F.x, F.n)-y)/np.linalg.norm(y), len(F.z))
    return out, T

def run_minima(kind, seed, D, starts=30):
    """Return the hidden T and the minima of the fit with degree D."""
    x, y, T = target(kind, seed)
    (_, _, F, _), = ascend(x, y, (D,))
    return T, *minima(F, starts, seed)
