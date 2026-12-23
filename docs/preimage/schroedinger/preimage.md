# Preimage

## Objective

For a density $n$ find a better way to describe the set of all possible underlying orthonormal two particle ensembles that also fulfill the Schrödinger equation

$$
    \mathbf{\Phi}(\mathbb{R}^d, \mathbb{R}, 2)[n]_\perp^S = \left\{\Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{R}, 2)[n]_\perp \mid P^S(\Phi)\right\}
$$

## Approach

From [Density & Orthonormality - Preimage](../density_and_orthonormality/preimage.md#solution) the form is already known

$$
    \phi_1=\sqrt{n}\cos\alpha \qquad \phi_2=\sqrt{n}\sin\alpha \qquad \int_{\mathbb{R}^d}n(x)e^{2i\alpha(x)}\,\mathrm{d}^dx=0
$$

and the [Schrödinger restriction](../squiggly_definitions.md#restrictions) demands a common potential $V$ and energies $E_1$, $E_2$ with

$$
    -\frac{1}{2}\Delta\phi_1+V\phi_1=E_1\phi_1 \qquad -\frac{1}{2}\Delta\phi_2+V\phi_2=E_2\phi_2
$$

Instead of dividing each equation by its wavefunction and equating for $V$ (and hoping for non-zero denominators), two combinations are taken: the difference eliminates $V$, the sum gives $V$.

### Two identities

$$
    \begin{aligned}
        \phi_1\nabla\phi_2-\phi_2\nabla\phi_1 &= n\nabla\alpha \\
        \|\nabla\phi_1\|_2^2+\|\nabla\phi_2\|_2^2 &= \left\|\nabla\sqrt{n}\right\|_2^2+n\|\nabla\alpha\|_2^2
    \end{aligned}
$$

??? note "Proof"

    $$
        \nabla\phi_1=\cos\alpha\nabla\sqrt{n}-\sqrt{n}\sin\alpha\nabla\alpha \qquad \nabla\phi_2=\sin\alpha\nabla\sqrt{n}+\sqrt{n}\cos\alpha\nabla\alpha
    $$
    
    $$
        \begin{aligned}
            &\phi_1\nabla\phi_2-\phi_2\nabla\phi_1 \\
            &= \sqrt{n}\cos\alpha\left(\sin\alpha\nabla\sqrt{n}+\sqrt{n}\cos\alpha\nabla\alpha\right)-\sqrt{n}\sin\alpha\left(\cos\alpha\nabla\sqrt{n}-\sqrt{n}\sin\alpha\nabla\alpha\right) \\
            &= n\left(\cos^2\alpha+\sin^2\alpha\right)\nabla\alpha &&\mid \cos^2\alpha+\sin^2\alpha=1 \\
            &= n\nabla\alpha
        \end{aligned}
    $$
    
    The second identity is the [Elements](../density_and_orthonormality/kinetic_energy.md#elements) formula before integration (the mixed terms $\mp2\sqrt{n}\cos\alpha\sin\alpha\nabla\sqrt{n}\cdot\nabla\alpha$ cancel).

### Difference

$\phi_2\cdot$(first equation) $-\phi_1\cdot$(second equation):

$$
    \begin{aligned}
        &-\frac{1}{2}\left(\phi_2\Delta\phi_1-\phi_1\Delta\phi_2\right)+V\left(\phi_2\phi_1-\phi_1\phi_2\right)=E_1\phi_2\phi_1-E_2\phi_1\phi_2 &&\mid \phi_2\Delta\phi_1-\phi_1\Delta\phi_2=\nabla\cdot\left(\phi_2\nabla\phi_1-\phi_1\nabla\phi_2\right) \\
        &\Leftrightarrow -\frac{1}{2}\nabla\cdot\left(\phi_2\nabla\phi_1-\phi_1\nabla\phi_2\right)=(E_1-E_2)\phi_1\phi_2 &&\mid \phi_1\nabla\phi_2-\phi_2\nabla\phi_1=n\nabla\alpha, \ \phi_1\phi_2=\frac{n}{2}\sin2\alpha \\
        &\Leftrightarrow \frac{1}{2}\nabla\cdot(n\nabla\alpha)=\frac{E_1-E_2}{2}n\sin2\alpha \\
        &\Leftrightarrow \nabla\cdot(n\nabla\alpha)=(E_1-E_2)n\sin2\alpha
    \end{aligned}
$$

The potential is gone and a single equation for the angle $\alpha$ is left. $n\nabla\alpha$ is (up to sign) the Wronskian of the two wavefunctions.

!!! success "Physicists math"

    Real physicists don't require non-zero denominators. Neither do Wronskians.

### Sum

$\phi_1\cdot$(first equation) $+\phi_2\cdot$(second equation):

$$
    \begin{aligned}
        &-\frac{1}{2}\left(\phi_1\Delta\phi_1+\phi_2\Delta\phi_2\right)+V\left(\phi_1^2+\phi_2^2\right)=E_1\phi_1^2+E_2\phi_2^2 \\
        &\qquad\mid \phi_1\Delta\phi_1+\phi_2\Delta\phi_2=\nabla\cdot\left(\phi_1\nabla\phi_1+\phi_2\nabla\phi_2\right)-\|\nabla\phi_1\|_2^2-\|\nabla\phi_2\|_2^2=\frac{1}{2}\Delta n-\left\|\nabla\sqrt{n}\right\|_2^2-n\|\nabla\alpha\|_2^2 \\
        &\qquad\mid \frac{1}{2}\Delta n-\left\|\nabla\sqrt{n}\right\|_2^2=\sqrt{n}\Delta\sqrt{n} \ \text{(from} \ \Delta\left(\sqrt{n}\right)^2=2\sqrt{n}\Delta\sqrt{n}+2\left\|\nabla\sqrt{n}\right\|_2^2\text{)} \\
        &\qquad\mid \phi_1^2+\phi_2^2=n, \ \phi_1^2=n\cos^2\alpha, \ \phi_2^2=n\sin^2\alpha \\
        &\Leftrightarrow -\frac{1}{2}\sqrt{n}\Delta\sqrt{n}+\frac{1}{2}n\|\nabla\alpha\|_2^2+Vn=n\left(E_1\cos^2\alpha+E_2\sin^2\alpha\right) \\
        &\qquad\mid n>0 \\
        &\qquad\mid E_1\cos^2\alpha+E_2\sin^2\alpha=\frac{E_1+E_2}{2}+\frac{E_1-E_2}{2}\cos2\alpha \\
        &\Leftrightarrow V=\frac{E_1+E_2}{2}+\frac{\Delta\sqrt{n}}{2\sqrt{n}}-\frac{1}{2}\|\nabla\alpha\|_2^2+\frac{E_1-E_2}{2}\cos2\alpha
    \end{aligned}
$$

For a constant $\alpha$ this is the single particle inversion $V=E+\frac{\Delta\sqrt{n}}{2\sqrt{n}}$ (compare [Single Particle](../../single_particle.md)).

### Back

Conversely, if $\alpha$ fulfils the difference equation and $V$ is defined by the sum, both Schrödinger equations hold where $n>0$: The two combinations are a linear system for the two residuals $r_k=-\frac{1}{2}\Delta\phi_k+V\phi_k-E_k\phi_k$

$$
    \begin{pmatrix}
        \phi_2 & -\phi_1 \\
        \phi_1 & \phi_2
    \end{pmatrix}\begin{pmatrix}
        r_1 \\
        r_2
    \end{pmatrix} = 0 \qquad \det\begin{pmatrix}
        \phi_2 & -\phi_1 \\
        \phi_1 & \phi_2
    \end{pmatrix} = \phi_1^2+\phi_2^2 = n > 0
$$

so $r_1=r_2=0$.

## Solution

!!! tip "Ensembles"

    $$
        \mathbf{\Phi}(\mathbb{R}^d, \mathbb{R}, 2)[n]_\perp^S = \left\{\sqrt{n}\begin{Bmatrix}
            \cos\alpha, \\
            \sin\alpha
        \end{Bmatrix} \mid \int_{\mathbb{R}^d}n(x)e^{2i\alpha(x)}\,\mathrm{d}^dx=0, \ \exists\varepsilon\in\mathbb{R}: \nabla\cdot(n\nabla\alpha)=\varepsilon n\sin2\alpha\right\}
    $$
    
    with $\varepsilon=E_1-E_2$ and the potential
    
    $$
        V=\bar{E}+\frac{\Delta\sqrt{n}}{2\sqrt{n}}-\frac{1}{2}\|\nabla\alpha\|_2^2+\frac{\varepsilon}{2}\cos2\alpha \qquad \bar{E}=\frac{E_1+E_2}{2}
    $$
    
    determined up to the constant $\bar{E}$.

??? warning "Regularity"

    Derived for $n>0$ and twice differentiable $\sqrt{n}$, $\alpha$. Where $n=0$ both wavefunctions vanish and the equations say nothing about $\alpha$ (compare [Closed Curves - Zeros](../density_and_orthonormality/closed_curves.md#zeros)). For rough $n$ or $\alpha$ the equation for $\alpha$ is to be read weakly, $\int_{\mathbb{R}^d}n\nabla\alpha\cdot\nabla\chi+\varepsilon n\sin2\alpha\,\chi\,\mathrm{d}^dx=0$ for all test functions $\chi$, like the [Domain](../squiggly_definitions.md#restrictions) warning of the Schrödinger restriction.

Integrating the equation for $\alpha$ only gives boundary terms, $\int_{\mathbb{R}^d}\nabla\cdot(n\nabla\alpha)\,\mathrm{d}^dx=0$, so

$$
    \varepsilon\int_{\mathbb{R}^d}n(x)\sin2\alpha(x)\,\mathrm{d}^dx = 0
$$

For $E_1\neq E_2$ orthogonality ($\Im\int ne^{2i\alpha}=0$) is automatic, as always for eigenfunctions to different energies. Only the normalisation balance $\int_{\mathbb{R}^d}n(x)\cos2\alpha(x)\,\mathrm{d}^dx=0$ is a genuine extra condition.

## Example

The Hermite functions $h_0$, $h_1$ ([Non-uniqueness](../density_and_orthonormality/non_uniqueness.md#first-ensemble)) are eigenfunctions of the harmonic oscillator $V=\frac{x^2}{2}$ with $E_1=\frac{1}{2}$, $E_2=\frac{3}{2}$. With $n=\frac{e^{-x^2}}{\sqrt{\pi}}(2x^2+1)$ and $\alpha=\arctan\sqrt{2}x$:

$$
    \begin{aligned}
        &\left(n(x)\alpha'(x)\right)' &&\mid n\alpha'=\frac{e^{-x^2}}{\sqrt{\pi}}(2x^2+1)\frac{\sqrt{2}}{1+2x^2}=\sqrt{\frac{2}{\pi}}e^{-x^2} \\
        &= -2\sqrt{\frac{2}{\pi}}xe^{-x^2} &&\mid \sin2\alpha=\frac{2\tan\alpha}{1+\tan^2\alpha}=\frac{2\sqrt{2}x}{1+2x^2} \\
        &= -n(x)\sin2\alpha(x)
    \end{aligned}
$$

so $\varepsilon=-1=E_1-E_2$. And the potential comes back ($\bar{E}=1$, $\cos2\alpha=\frac{1-\tan^2\alpha}{1+\tan^2\alpha}=\frac{1-2x^2}{1+2x^2}$):

$$
    \begin{aligned}
        &V &&\mid \frac{f''}{f}=\left(\frac{f'}{f}\right)'+\left(\frac{f'}{f}\right)^2, \ \frac{\left(\sqrt{n}\right)'}{\sqrt{n}}=-x+\frac{2x}{2x^2+1} \\
        &= 1+\frac{1}{2}\left(-1+\frac{2-4x^2}{(2x^2+1)^2}+x^2-\frac{4x^2}{2x^2+1}+\frac{4x^2}{(2x^2+1)^2}\right)-\frac{1}{(2x^2+1)^2}-\frac{1}{2}\frac{1-2x^2}{1+2x^2} \\
        &= \frac{1}{2}+\frac{x^2}{2}-\frac{4x^2+1-2x^2}{2(2x^2+1)} \\
        &= \frac{x^2}{2}
    \end{aligned}
$$

## Euler-Lagrange

The equation for $\alpha$ is exactly the Euler-Lagrange equation of the kinetic energy ([Kinetic Energy - Elements](../density_and_orthonormality/kinetic_energy.md#elements)) under the orthonormality constraint. With real Lagrange multipliers $a$, $b$ for $\int n\cos2\alpha=0$, $\int n\sin2\alpha=0$, the variation of

$$
    \frac{1}{2}\int_{\mathbb{R}^d}n\|\nabla\alpha\|_2^2\,\mathrm{d}^dx-a\int_{\mathbb{R}^d}n\cos2\alpha\,\mathrm{d}^dx-b\int_{\mathbb{R}^d}n\sin2\alpha\,\mathrm{d}^dx
$$

vanishes iff (integration by parts)

$$
    \nabla\cdot(n\nabla\alpha)=2n\left(a\sin2\alpha-b\cos2\alpha\right)=2rn\sin2(\alpha-c) \qquad a=r\cos2c, \ b=r\sin2c
$$

which is the Schrödinger equation for the rotated angle $\alpha-c$ with $\varepsilon=2r$. [Rotations](../density_and_orthonormality/preimage.md#rotations) don't change the kinetic energy, so:

!!! tip "Euler-Lagrange"

    The critical points of the kinetic energy on $\mathbf{\Phi}(\mathbb{R}^d, \mathbb{R}, 2)[n]_\perp$ are the rotated Schrödinger ensembles, and
    
    $$
        \mathcal{T}(\mathbb{R}^d, \mathbb{R}, 2)[n]_\perp^S = \left\{\braket{\hat{T}}_\Phi \mid \Phi \ \text{critical point of} \ \braket{\hat{T}} \ \text{on} \ \mathbf{\Phi}(\mathbb{R}^d, \mathbb{R}, 2)[n]_\perp\right\}
    $$
    
    In particular the [minimum](../density_and_orthonormality/kinetic_energy.md#minimum) is a critical point, so
    
    $$
        T(\mathbb{R}^d, \mathbb{R}, 2)[n]_\perp^S = T(\mathbb{R}^d, \mathbb{R}, 2)[n]_\perp
    $$

??? warning "Formal"

    The Lagrange multiplier rule needs the minimum to be regular enough for the [Regularity](#solution) above and the constraint to be non-degenerate: $\int_{\mathbb{R}^d}ne^{2i\alpha}\delta\alpha\,\mathrm{d}^dx$ must reach all of $\mathbb{C}$ when varying $\delta\alpha$. It degenerates only if $e^{2i\alpha}$ lies on a single line through $0$ wherever $n>0$, i.e. $u$ only takes the values $\pm e$, $\pm e^\perp$ of a fixed orthonormal pair: the split ensembles of [Closed Curves - Zeros](../density_and_orthonormality/closed_curves.md#zeros). A rigorous proof is missing.
    
    The direction $T(\mathbb{R}^d, \mathbb{R}, 2)[n]_\perp^S\geq T(\mathbb{R}^d, \mathbb{R}, 2)[n]_\perp$ is rigorous ([Squiggly Relations - Restrictions](../squiggly_relations.md#restrictions)), and [Ground State](ground_state.md) proves equality rigorously whenever $n$ is the density of a ground state.

So the old suspicion is confirmed: Euler-Lagrange on the [kinetic energy elements](../density_and_orthonormality/kinetic_energy.md#elements) gives the same as Schrödinger, and Schrödinger alone doesn't pick a single kinetic energy, it picks the critical ones. Which one is the physical one is decided in [Ground State](ground_state.md).
