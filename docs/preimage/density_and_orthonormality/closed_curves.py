import numpy as np
from scipy.special import erf, erfc
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import interp1d
import matplotlib.pyplot as plt

# density of the first two Hermite functions
n = lambda x: np.exp(-x**2)*(2*x**2+1)/np.sqrt(np.pi)
s = lambda x: erf(x) + 1 - np.exp(-x**2)*x/np.sqrt(np.pi) #quantile coordinate t=s(x)
T_W = 1 - np.sqrt(np.e*np.pi/2)*erfc(1/np.sqrt(2))

t = np.linspace(0, 2, 200001)[1:-1]
xg = np.linspace(-9, 9, 400001)
x_of_t = interp1d(s(xg), xg)
x = x_of_t(t)
nt = n(x) #weight n~(t)

curves = {}
# explicit construction: circle
curves['circle (explicit construction)'] = np.pi*t
# Hermite ensemble h_0, h_1: theta = 2 alpha = 2 arctan(sqrt(2) x), rotated by pi to start in the same direction
curves['Hermite $h_0, h_1$ (ground state)'] = 2*np.arctan(np.sqrt(2)*x) + np.pi
# best centrally symmetric curve: kappa = pi/(w J) with the 1-periodic w(t) = n~(t)^2 + n~(t+1)^2
ns = lambda tau: n(x_of_t(np.clip(tau, t[0], t[-1])))
w = lambda tau: ns(tau % 1)**2 + ns(tau % 1 + 1)**2
th = np.linspace(t[0], 1, 100001)
J = np.trapezoid(1/w(th), th)
curves['best centrally symmetric'] = cumulative_trapezoid(np.pi/(w(t)*J), t, initial=0)
# doubly traversed circle
curves['double circle'] = 2*np.pi*t

fig, axs = plt.subplots(ncols=2, figsize=(11, 5))
for label, theta in curves.items():
    gamma = cumulative_trapezoid(np.exp(1j*theta), t, initial=0)
    kappa = np.gradient(theta, t)
    T = T_W + np.trapezoid(nt**2*kappa**2, t)/8
    assert abs(gamma[-1]) < 1e-3 #closed
    axs[0].plot(gamma.real, gamma.imag, label=rf'{label}: $T={T:.3f}$')
    axs[1].plot(t, kappa, lw=0.8)
axs[0].plot(0, 0, 'k.')
axs[0].set_aspect('equal')
axs[0].set_title(r'closed curves $\gamma(t)=\int_0^te^{2i\alpha}\,\mathrm{d}\tau$')
fig.legend(fontsize=9, loc='lower center', ncol=2)
axs[1].set_ylim(0, 3*np.pi)
axs[1].set_xlabel('$t$')
axs[1].set_title(r'curvature $\kappa(t)$ and weight $\tilde{n}(t)^2$ (dashed)')
ax2 = axs[1].twinx()
ax2.plot(t, nt**2, 'k--', lw=0.8)
ax2.set_ylim(0, None)

fig.tight_layout(rect=(0, 0.1, 1, 1))
fig.savefig('closed_curves.png', dpi=200)
#plt.show()
