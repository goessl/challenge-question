# Kinetic Energy

What is the kinetic energy of a [candidate](root_flipping.md#solution)? Two forms, one to calculate and one to understand.

## To calculate

!!! tip "Kinetic energy of a flip"

    $$
        T_\varepsilon = \frac{1}{2\sqrt{\pi}}\int_\mathbb{R}e^{-x^2}\left|p_\varepsilon'(x)-xp_\varepsilon(x)\right|^2\,\mathrm{d}x = \vec{u}_\varepsilon^\dagger T\vec{u}_\varepsilon
    $$

This is a [Gaussian-polynomial integral](../products/oh_look_a_polynomial.md#gaussian-polynomial-integral), so it is exact once the zeros are known.

??? note "Proof"

    $$
        \begin{aligned}
            &T_\varepsilon &&\mid \braket{\hat{T}}=\frac{1}{2}\sum_k\int_\mathbb{R}|\phi_k'(x)|^2\,\mathrm{d}x \\
            &= \frac{1}{2}\int_\mathbb{R}\phi_1'(x)^2+\phi_2'(x)^2\,\mathrm{d}x &&\mid r_\varepsilon'=\phi_1'+i\phi_2' \\
            &= \frac{1}{2}\int_\mathbb{R}|r_\varepsilon'(x)|^2\,\mathrm{d}x &&\mid r_\varepsilon'(x)=\frac{e^{-\frac{x^2}{2}}}{\sqrt[4]{\pi}}\left(p_\varepsilon'(x)-xp_\varepsilon(x)\right) \\
            &= \frac{1}{2\sqrt{\pi}}\int_\mathbb{R}e^{-x^2}\left|p_\varepsilon'(x)-xp_\varepsilon(x)\right|^2\,\mathrm{d}x
        \end{aligned}
    $$

## To understand

From [Preimage - Kinetic Energy](../../preimage/density_and_orthonormality/kinetic_energy.md#elements) we know

$$
    T_\varepsilon = T_W[n]+\frac{1}{2}\int_\mathbb{R}n(x)\alpha_\varepsilon'(x)^2\,\mathrm{d}x \qquad T_W[n]=\frac{1}{8}\int_\mathbb{R}\frac{n'(x)^2}{n(x)}\,\mathrm{d}x
$$

and the angle is now the argument of a polynomial:

$$
    \begin{aligned}
        &\alpha_\varepsilon'(x) &&\mid \alpha_\varepsilon=\arg p_\varepsilon=\Im\ln p_\varepsilon \\
        &= \Im\frac{p_\varepsilon'(x)}{p_\varepsilon(x)} &&\mid p_\varepsilon(x)=|c|\prod_{j=1}^D\left(x-a_j-i\varepsilon_jb_j\right) \\
        &= \Im\sum_{j=1}^D\frac{1}{x-a_j-i\varepsilon_jb_j} \\
        &= \sum_{j=1}^D\varepsilon_j\frac{b_j}{(x-a_j)^2+b_j^2} &&\mid \ell_j(x)\overset{!}{=}\frac{b_j}{(x-a_j)^2+b_j^2} \\
        &= \sum_{j=1}^D\varepsilon_j\ell_j(x)
    \end{aligned}
$$

Every pair of zeros contributes one Lorentzian, centered at its real part with its imaginary part as width. Flipping the zero flips its sign.

!!! tip "Kinetic energy of a flip"

    $$
        T_\varepsilon = T_W[n]+\frac{1}{2}\sum_{j,k=1}^D\varepsilon_j\varepsilon_kL_{jk} \qquad L_{jk}=\int_\mathbb{R}n(x)\ell_j(x)\ell_k(x)\,\mathrm{d}x
    $$

This is the energy of $D$ coupled spins $\varepsilon_j=\pm1$ (an [Ising model](https://en.wikipedia.org/wiki/Ising_model) in which everybody is coupled to everybody). All couplings are positive for non-real zeros, so the spins prefer to be antiparallel. Therefore:

- **The highest candidate** has all zeros on the same side of the real axis, as then all products $\varepsilon_j\varepsilon_k=1$.
- **The average over all candidates** is $T_W[n]+\frac{1}{2}\text{tr}\,L$, as $\varepsilon_j\varepsilon_k$ averages to $\delta_{jk}$.
- **The difference of two candidates** contains only $L_{jk}$ with $j\neq k$, as $\varepsilon_j^2=1$. For those both denominators cancel against factors of $p_n$

    $$
        n(x)\ell_j(x)\ell_k(x) = \frac{e^{-x^2}}{\sqrt{\pi}}|c|^2b_jb_k\prod_{l\neq j,k}\left((x-a_l)^2+b_l^2\right) \qquad j\neq k
    $$
    
    and a Gaussian-polynomial integral remains.

!!! warning "Which one is it?"

    The pair that was hidden can be any of them, neither always the lowest nor always the highest. The choice is made by orthonormality alone, see [Pauli Test](pauli_test.md).
