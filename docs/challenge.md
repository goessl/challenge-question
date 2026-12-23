# Challenge

An ensemble of one-dimensional, orthonormal wavefunctions $\Phi$

$$
    \Phi=\{\phi_k\}_{k=1}^N \qquad \phi_k\in \mathcal{S}(\mathbb{R}, \mathbb{R}) \qquad \Braket{\phi_k|\phi_l}_{L^2(\mathbb{R})}=\delta_{kl} \ ,
$$

that all fulfill the Schrödinger equation for some unknown potential $V$

$$
    V:\mathbb{R}\to\mathbb{R} \qquad -\frac{1}{2}\phi_k''+V\phi_k = E_k\phi_k \ ,
$$

have a density $n$

$$
    n:\mathbb{R}\to\mathbb{R}_0^+ \qquad n=\sum_{k=1}^N|\phi_k|^2 \ .
$$

What is the density to kinetic energy functional $T[n]$

$$
    \braket{\hat{T}} = -\frac{1}{2}\int_\mathbb{R}\sum_{k=1}^N\phi_k^*(x)\phi_k''(x)\,\mathrm{d}x \ ?
$$

The following shizo-scribbles will regurgitate the one particle case and then study the limited two particle case, for now.

!!! danger "Restrictions"

    Currently the wavefunctions are restricted to the Schwartz space, which is probably necessary for the integrals to converge. All findings should be extendable to $L^2(\mathbb{R}, \mathbb{C})$ where the kinetic energy is finite ($H^1$?).

## Hohenberg-Kohn

[Hohenberg & Kohn](further_readings.md) showed that there must exist a mapping from the **non-degenerate ground state** particle density $n(x)$

- to the potential $V(x)$ up to an additive constant and
- to the kinetic energy $\braket{\hat{T}}$.

!!! tip "Generality"

    This work will study & explore the functional $T[n]$ in the more general way by neither requiring non-degeneracy nor a ground state.

!!! danger "Space of wavefunctions"

    - Are all states in general representable as position space wavefunctions?
    - What is the space of possible wavefunctions? Maybe more than $L^2(\mathbb{R})$?
    - What about unbounded (unormalisable) states and their amplitude in the infinite?
    
    So many questions about the mathematical foundation of quantum mechanics ...
    
    Proposed formulation:
    
    Let $\mathcal{H}$ be a complex Hilbert space, with a continuous (orthonormal and complete) basis $\ket{x}$ where $x\in\mathbb{R}$.
    Then we name
    
    - the position operator $\hat{X}=\int_\mathbb{R}x\ket{x}\bra{x}\,\mathrm{d}x$,
    - the momentum operator $\hat{P}=\int_\mathbb{R}p\ket{p}\bra{p}\,\mathrm{d}p$ with $\braket{x|p}=\frac{e^{+\frac{i}{\hbar}xp}}{\sqrt{2\pi\hbar}}$ and
    - the kinetic energy $\hat{T}=\frac{\hat{P}^2}{2m}$.
    
    Then let
    
    - the potential operator $\hat{V}$ be local and position dependent,
    - the Hamiltonian operator $\hat{H}=\hat{T}+\hat{V}$,
    - $\left\{\ket{\phi_k}\right\}_k$ be eigenstates of the Hamiltonian,
    - $\hat{\rho}=\sum_k\ket{\phi_k}\bra{\phi_k}$ the density operator and
    - $n(x)=\braket{x|\hat{\rho}|x}$ the probability density distribution.
