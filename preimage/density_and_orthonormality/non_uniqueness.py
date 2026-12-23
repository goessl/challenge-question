import numpy as np
from scipy.special import erf
from scipy.integrate import quad
import matplotlib.pyplot as plt

fig, axs = plt.subplots(nrows=2, sharex=True, sharey=True, figsize=(6, 8))


phi_1 = lambda x: np.exp(-x**2/2) / np.sqrt(np.sqrt(np.pi))
phi_2 = lambda x: np.exp(-x**2/2)*x * np.sqrt(2 / np.sqrt(np.pi))
phi_1p = lambda x: -np.exp(-x**2/2)*x / np.sqrt(np.sqrt(np.pi)) #phi_1'
phi_2p = lambda x: -np.exp(-x**2/2)*(x**2-1)*np.sqrt(2/np.sqrt(np.pi)) #phi_2'
n = lambda x: phi_1(x)**2 + phi_2(x)**2

assert np.isclose(quad(lambda x: phi_1(x)**2, -np.inf, +np.inf)[0], 1) #normalisation of phi_1
assert np.isclose(quad(lambda x: phi_2(x)**2, -np.inf, +np.inf)[0], 1) #normalisation of phi_2
assert np.isclose(quad(lambda x: phi_1(x)*phi_2(x), -np.inf, +np.inf)[0], 0) #orthogonalisation
assert np.isclose(quad(n, -np.inf, +np.inf)[0], 2) #normalisation of n
assert np.isclose(quad(lambda x: (phi_1p(x)**2+phi_2p(x)**2)/2, -np.inf, +np.inf)[0], 1) #T

x = np.linspace(-4, +4, 1000)
axs[0].set_title(r'$\Phi$')
axs[0].plot(x, phi_1(x), lw=0.5, label=r'$\phi_1$')
axs[0].plot(x, phi_2(x), lw=0.5, label=r'$\phi_2$')
axs[0].plot(x, n(x), label='$n$')
axs[0].legend()


s = lambda x: erf(x) - np.exp(-x**2)*x/np.sqrt(np.pi) + 1
a = lambda x: np.pi/2 * s(x)
psi_1 = lambda x: np.sqrt(n(x)) * np.cos(a(x))
psi_2 = lambda x: np.sqrt(n(x)) * np.sin(a(x))
n_psi = lambda x: psi_1(x)**2 + psi_2(x)**2

assert np.isclose(quad(lambda x: psi_1(x)**2, -np.inf, +np.inf)[0], 1) #normalisation of psi_1
assert np.isclose(quad(lambda x: psi_2(x)**2, -np.inf, +np.inf)[0], 1) #normalisation of psi_2
assert np.isclose(quad(lambda x: psi_1(x)*psi_2(x), -np.inf, +np.inf)[0], 0) #orthogonalisation
assert np.allclose(n(x), n_psi(x)) #equivalence of n
n_p = lambda x: 2*(phi_1(x)*phi_1p(x)+phi_2(x)*phi_2p(x))
assert np.isclose(quad(lambda x: (n_p(x)**2/n(x) if not np.isclose(n(x), 0) else 0)+np.pi**2*n(x)**3, -np.inf, +np.inf)[0]/8, 1.150453508351965017) #T

axs[1].set_title(r'$\Psi$')
axs[1].plot(x, psi_1(x), lw=0.5, label=r'$\psi_1$')
axs[1].plot(x, psi_2(x), lw=0.5, label=r'$\psi_2$')
axs[1].plot(x, n_psi(x), label='$n$')
axs[1].set_xlabel('$x$')
axs[1].legend()


fig.tight_layout()
fig.savefig('non_uniqueness.png', dpi=300)
#plt.show()
