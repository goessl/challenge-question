# Ground State

## Objective

[Euler-Lagrange](preimage.md#euler-lagrange) showed that the Schrödinger restriction alone keeps every critical kinetic energy. Physically the selection is done by the energy ([Immediate Deductions - Time filters by kinetic energy](../../immediate_deductions.md#time-filters-by-kinetic-energy)). Make this precise for ground states.

## Definition

!!! tip "Ground state restriction"

    $$
        P^{S_0}(\Phi) \quad \Leftrightarrow \quad \exists V:\mathbb{R}^d\to\mathbb{R} \ \text{bounded below} \mid E_V(\Phi)=\min\left\{E_V(\Psi) \mid \Psi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)_\perp\right\}<\infty
    $$
    
    for $\Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)$, with the total energy
    
    $$
        E_V(\Psi) = \braket{\hat{T}}_\Psi+\int_{\mathbb{R}^d}V(x)D(\Psi)(x)\,\mathrm{d}^dx \in \left]-\infty, \infty\right]
    $$

$E_V$ is well defined because $V$ is bounded below and $\int_{\mathbb{R}^d}D(\Psi)(x)\,\mathrm{d}^dx=N$ for orthonormal $\Psi$.

So $\Phi$ is the ground state of $N$ non-interacting fermions in the potential $V$. For potentials with at least $N$ bound states below the continuum these are the $N$ lowest eigenstates (aufbau principle), so formally $P^{S_0}\Rightarrow P^S$ (the Euler-Lagrange equations of $E_V$ under orthonormality are the Schrödinger equations after diagonalising the Lagrange multipliers). This is not needed below.

## Solution

!!! tip "Ground state"

    $$
        \Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp^{S_0} \qquad \Rightarrow \qquad \braket{\hat{T}}_\Phi = T(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp
    $$
    
    so
    
    $$
        \mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp^{S_0} \subseteq \left\{T(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp\right\}
    $$
    
    and if $n$ is the density of a ground state that fulfills the Schrödinger equation, $\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp^{S, S_0}\neq\{\}$,
    
    $$
        T(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp^S = T(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp
    $$

The potential drops out because all candidates share the same density, so among them the ground state is the one with the lowest kinetic energy.

??? note "Proof"

    Let $V$ be the potential of $\Phi$. $\int_{\mathbb{R}^d}V(x)n(x)\,\mathrm{d}^dx$ is finite: $>-\infty$ because $V$ is bounded below, $<\infty$ because $E_V(\Phi)<\infty$ and $\braket{\hat{T}}_\Phi\geq0$. For every $\Psi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp$:
    
    $$
        \begin{aligned}
            &\braket{\hat{T}}_\Phi &&\mid D(\Phi)=n \\
            &= E_V(\Phi)-\int_{\mathbb{R}^d}V(x)n(x)\,\mathrm{d}^dx &&\mid P^{S_0}(\Phi), \ \Psi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)_\perp \\
            &\leq E_V(\Psi)-\int_{\mathbb{R}^d}V(x)n(x)\,\mathrm{d}^dx &&\mid D(\Psi)=n \\
            &= \braket{\hat{T}}_\Psi
        \end{aligned}
    $$
    
    So $\braket{\hat{T}}_\Phi\in\mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp$ is a lower bound of $\mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp$, hence its minimum.
    
    For the last statement take $\Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp^{S, S_0}$:
    
    $$
        T(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp \leq T(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp^S \leq \braket{\hat{T}}_\Phi = T(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp
    $$
    
    by [Squiggly Relations - Restrictions](../squiggly_relations.md#restrictions), $\Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp^S$ and the first statement.

## Examples

### Harmonic oscillator ground state

The Hermite functions $h_0$, $h_1$ ([Non-uniqueness](../density_and_orthonormality/non_uniqueness.md#first-ensemble)) with the density $n(x)=\frac{e^{-x^2}}{\sqrt{\pi}}(2x^2+1)$ are the ground state of two particles in the harmonic oscillator $V(x)=\frac{x^2}{2}$:

!!! tip "Harmonic oscillator"

    $$
        \{h_0, h_1\}\in\mathbf{\Phi}(\mathbb{R}, \mathbb{K}, 2)[n]_\perp^{S, S_0} \qquad \Rightarrow \qquad T(\mathbb{R}, \mathbb{K}, 2)[n]_\perp^S = T(\mathbb{R}, \mathbb{K}, 2)[n]_\perp = 1
    $$

This answers the [challenge](../squiggly_definitions.md#kinetic-energy) for this density. The minimum over [closed curves](../density_and_orthonormality/closed_curves.md#examples) found numerically ($0.9999\dots$) agrees.

??? note "Proof"

    $P^S$: $-\frac{1}{2}h_j''+\frac{x^2}{2}h_j=\left(j+\frac{1}{2}\right)h_j$.
    
    $P^{S_0}$: For $\Psi\in\mathbf{\Phi}(\mathbb{R}, \mathbb{K}, 2)_\perp$ the occupations of the Hermite functions
    
    $$
        p_j = \sum_{\psi\in\Psi}\left|\braket{h_j|\psi}_{L^2(\mathbb{R}, \mathbb{K})}\right|^2
    $$
    
    fulfill $0\leq p_j\leq\|h_j\|_{L^2(\mathbb{R}, \mathbb{K})}^2=1$ (Bessel's inequality for the orthonormal $\Psi$) and $\sum_jp_j=\sum_{\psi\in\Psi}\|\psi\|_{L^2(\mathbb{R}, \mathbb{K})}^2=2$ (Parseval, the Hermite functions are a complete orthonormal basis). Filling the bathtub from the bottom:
    
    $$
        \begin{aligned}
            &E_V(\Psi) &&\mid \hat{H}h_j=\left(j+\frac{1}{2}\right)h_j \\
            &= \sum_{j=0}^\infty\left(j+\frac{1}{2}\right)p_j &&\mid \sum_{j=0}^\infty p_j=2 \\
            &= 3+\sum_{j=0}^\infty(j-1)p_j \\
            &= 3-p_0+\sum_{j=2}^\infty(j-1)p_j &&\mid p_0\leq1, \ p_j\geq0 \\
            &\geq 2 \\
            &= \frac{1}{2}+\frac{3}{2} \\
            &= E_V(\{h_0, h_1\})
        \end{aligned}
    $$
    
    Kinetic energy: [Non-uniqueness](../density_and_orthonormality/non_uniqueness.md#first-ensemble).

### Harmonic oscillator excited state

The Schrödinger restriction alone is not enough. Take $h_0$, $h_2$ with the density $n=h_0^2+h_2^2$. They are eigenfunctions of the same harmonic oscillator,

$$
    \{h_0, h_2\}\in\mathbf{\Phi}(\mathbb{R}, \mathbb{R}, 2)[n]_\perp^S \qquad \braket{\hat{T}}_{\{h_0, h_2\}} = \frac{1}{4}+\frac{5}{4} = \frac{3}{2}
$$

but not its ground state. And indeed the [Explicit Construction](../density_and_orthonormality/explicit_construction.md#two-particles) is already cheaper ($T_W[n]=0.454\dots$, numerically):

$$
    T(\mathbb{R}, \mathbb{R}, 2)[n]_\perp \leq T_W[n]+\frac{\pi^2}{8}\int_\mathbb{R}n(x)^3\,\mathrm{d}x = 1.126\dots < \frac{3}{2}
$$

So $\frac{3}{2}\in\mathcal{T}(\mathbb{R}, \mathbb{R}, 2)[n]_\perp^S$ is not the minimum. The bounds of [Kinetic Energy](../density_and_orthonormality/kinetic_energy.md#sets) and [Centrally symmetric curves](../density_and_orthonormality/closed_curves.md#centrally-symmetric-curves) give (numerically, $\lambda_1[n]=0.578\dots$)

$$
    \underbrace{T_W[n]+\frac{\pi^2}{16}\lambda_1[n]}_{0.811\dots} \leq T(\mathbb{R}, \mathbb{R}, 2)[n]_\perp \leq \underbrace{T_\text{sym}[n]}_{0.995\dots}
$$

and a numerical minimisation over closed curves gives $0.973\dots$. By [Euler-Lagrange](preimage.md#euler-lagrange) this minimum is (formally) also Schrödinger, so $\mathcal{T}(\mathbb{R}, \mathbb{R}, 2)[n]_\perp^S$ has at least two elements.

!!! question "Ground state densities"

    Is every density $n$ with $\|n\|_{L^1(\mathbb{R}^d, \mathbb{R}_0^+)}=N$ and $T_W[n]<\infty$ the density of a ground state (*non-interacting v-representability*)? Then $T(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp^S = T(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp$ would hold rigorously for all of them. Is the minimum of the excited example the ground state of its potential?
