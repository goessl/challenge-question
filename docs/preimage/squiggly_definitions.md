# Squiggly Definitions

## Space

Let the configuration space and field be

!!! tip "Space"

    $$
        \mathbb{R}^d \quad d\in\mathbb{N}^+ \qquad \mathbb{K}\in\{\mathbb{R}, \mathbb{C}\}
    $$

??? warning "Generalise"

    TODO: open subset of $\mathbb{R}^d$ sufficient?

## Densities & Ensembles

Define particle densities as

!!! tip "Densities"

    $$
        n \in L^1(\mathbb{R}^d, \mathbb{R}_0^+)
    $$

Define ensembles as the multisets

!!! tip "Ensembles"

    $$
        \mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N) = \left\{\Phi=\left\{\phi_k\right\}_{k=1}^N \mid \phi_k\in L^2(\mathbb{R}^d, \mathbb{K})\right\} \qquad N\in\mathbb{N}_0
    $$

??? warning "Calligraphic greek"

    Need something like `\mathcal{\Phi}`.

Densities and ensembles are connected via

!!! tip "Born rule"

    $$
        D:\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)\to L^1(\mathbb{R}^d, \mathbb{R}_0^+) \qquad D(\Phi)=\sum_{\phi\in\Phi}|\phi|^2
    $$

with the important property

$$
    D\left(\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)\right) = \begin{cases}
        L^1(\mathbb{R}^d, \mathbb{R}_0^+) & N\in\mathbb{N}^+ \\
        \{0\} & N=0
    \end{cases}
$$

??? note "Proof"

    TODO
    
    - $\text{ran}\,D\subseteq L^1(\mathbb{R}^d, \mathbb{R}_0^+)$
    
        $$
            \begin{aligned}
                &\int_{\mathbb{R}^d}D(\Phi)(x)\,\mathrm{d}^dx &&\mid D(\Phi)=\sum_{\phi\in\Phi}|\phi|^2 \\
                &= \int_{\mathbb{R}^d}\sum_{\phi\in\Phi}|\phi(x)|^2\,\mathrm{d}^dx &&\mid N<\infty \\
                &= \sum_{\phi\in\Phi}\int_{\mathbb{R}^d}|\phi(x)|^2\,\mathrm{d}^dx &&\mid \|f\|_{L^2(\mathbb{R}^d, \mathbb{K})}^2=\int_{\mathbb{R}^d}|f(x)|^2\,\mathrm{d}^dx \\
                &= \sum_{\phi\in\Phi}\|\phi\|_{L^2(\mathbb{R}^d, \mathbb{K})}^2 &&\mid N<\infty, \|\phi\|_{L^2(\mathbb{R}^d, \mathbb{K})}^2<\infty \\
                &< \infty \\
                &\Rightarrow \ D(\Phi)\in L^1(\mathbb{R}^d, \mathbb{R}_0^+)
            \end{aligned}
        $$
    
    $\text{ran}\,D\supseteq L^1(\mathbb{R}^d, \mathbb{R}_0^+)$: For any $n\in L^1(\mathbb{R}^d, \mathbb{R}_0^+)$ take $\Phi=\{\sqrt{n/N}\}_{k=1}^N$.
    
    $$
        D\left(\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, 0)\right) = D\left(\left\{\{\}\right\}\right) = \{0\}
    $$

Similarly, as in [Single Particle](../single_particle.md), the inverse mapping to the preimage

$$
    \begin{aligned}
        D_{\mathbb{K},N}^{-1} &: L^1(\mathbb{R}^d, \mathbb{R}_0^+)\to\mathcal{P}\left(\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)\right) \\
        D_{\mathbb{K},N}^{-1}(n) &= \left\{\Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N) \mid D(\Phi)=n\right\}
    \end{aligned}
$$

will be explored. For two particles it is just a little bit more effort.

## Restrictions

The restrictions posed in the [Challenge](../challenge.md), will be tightened step by step, are defined unambiguously as

!!! tip "Density restriction"

    $$
        P[n](\Phi) \quad \Leftrightarrow \quad D(\Phi)=n
    $$

!!! tip "Orthonormality restriction"

    $$
        P_\perp(\Phi) \quad \Leftrightarrow \quad \bigwedge_{kl}\braket{\phi_k|\phi_l}_{L^2(\mathbb{R}^d, \mathbb{K})}=\delta_{kl}
    $$

??? warning "Indexing"

    $\Phi$ is a multiset, so actually it shouldn't be indexed.
    
    Better proposal:
    
    $$
        \hat{\rho}=\sum_{\phi\in\Phi}\ket{\phi}\bra{\phi} \quad \hat{\rho}^2=\hat{\rho} \ \land \ \text{tr}\,\hat{\rho}=|\Phi|
    $$
    
    but would require additional introduction of $\hat{\rho}$ & Dirac notation.
    
    Or how about using multiplicity like for eigenvalues?
    
    $$
        \braket{\phi|\psi}=\delta_{\phi\psi} \ \land \ m_\Phi(\phi)=1
    $$

!!! tip "Schrödinger restriction"

    $$
        P^S(\Phi) \quad \Leftrightarrow \quad \exists V:\mathbb{R}^d\to\mathbb{R}, E:\Phi\to\mathbb{R} \mid \hat{T}\ket{\phi}+\hat{V}(\hat{X})\ket{\phi}=E(\phi)\ket{\phi} \ \forall \phi\in\Phi
    $$

??? warning "Domain"

    Currently not perfect because only introduction of Dirac notation.
    
    Second derivative may not be defined, so position space Hamiltonian is out.
    
    $$
        -\frac{\nabla^2}{2}\phi+V\phi=E(\phi)\phi
    $$
    
    Better definition: Let Hamiltonian act to the left on test functions.
    
    $$
        \left(\bra{\chi}\left(-\frac{\nabla^2}{2}+V\right)\right)\ket{\phi}=E(\phi)\braket{\chi|\phi}_{L^2(\mathbb{R}^d, \mathbb{K})} \ \forall\chi\in\mathcal{S}(\mathbb{R}^d, \mathbb{K})
    $$

such that

$$
    \begin{aligned}
        \mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)_P &= \{\Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N) \mid \bigwedge_{p\in P}p(\Phi)\} \\
        P &\subseteq \{P[n] \mid n\in L^1(\mathbb{R}^d, \mathbb{R}_0^+)\}\cup\{P_\perp, P^S\}
    \end{aligned}
$$

with

!!! tip "Restricted ensembles"

    $$
        \begin{aligned}
            \mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n] &= \left\{\Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N) \mid P[n](\Phi)\right\} = D_{\mathbb{K},N}^{-1}(n) \\
            \mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)_\perp &= \left\{\Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N) \mid P_\perp(\Phi)\right\} \\
            \mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)^S &= \left\{\Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N) \mid P^S(\Phi)\right\}
        \end{aligned}
    $$

and their intersections, e.g.

$$
    \mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp^S = \left\{\Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N) \mid P[n](\Phi)\land P_\perp(\Phi)\land P^S(\Phi)\right\}
$$

??? note "Proof"

    $$
        \left\{a\in A \mid P(a)\right\} \cap \left\{a\in A \mid Q(a)\right\} = \left\{a\in A \mid P(a) \land Q(a)\right\}
    $$

The same configuration notation $(\mathbb{R}^d, \mathbb{K}, N)$ and predicate notation $[n]$, ${}_\perp$, ${}^S$ will be used for all sets.

``` mermaid
block-beta
    columns 5
    space:2 n000["$$\{\}$$"] space:2
    space:5
    n001["$$[n]$$"] space n100["$${}^S$$"] space n010["$${}_\perp$$"]
    space:5
    n101["$$[n]^S$$"] space n011["$$[n]_\perp$$"] space n110["$${}_\perp^S$$"]
    space:5
    space:2 n111["$$[n]_\perp^S$$"] space:2
    
    n000 --- n001
    n000 --- n010
    n000 --- n100
    n001 --- n011
    n001 --- n101
    n010 --- n011
    n010 --- n110
    n100 --- n101
    n100 --- n110
    n011 --- n111
    n101 --- n111
    n110 --- n111
```

## Kinetic energy

Just to be sure, instead of the given kinetic energy formula, the quantum mechanics momentum version shall be used.

$$
    \begin{aligned}
        \braket{\hat{T}}_\phi &= \int_{\mathbb{R}^d}\phi(x)^*\frac{-\nabla^2}{2}\phi(x)\,\mathrm{d}^dx &&\mid \text{integration by parts} \\
        &= \frac{1}{2}\|\nabla\phi\|_{L^2(\mathbb{R}^d,\mathbb{K}^d)}^2 &&\mid \text{Plancherel} \\
        &= \frac{1}{2}\|\mathcal{F}[\nabla\phi]\|_{L^2(\mathbb{R}^d,\mathbb{C}^d)}^2 &&\mid \mathcal{F}[\nabla\phi](k)=ik\,\mathcal{F}[\phi](k) \\
        &= \frac{1}{2}\|i\,\cdot\,\mathcal{F}[\phi]\|_{L^2(\mathbb{R}^d,\mathbb{C}^d)}^2 &&\mid |i|=1 \\
        &= \frac{1}{2}\|\,\cdot\,\mathcal{F}[\phi]\|_{L^2(\mathbb{R}^d,\mathbb{C}^d)}^2 &&\mid \|f\|_{L^2(\mathbb{R}^d,\mathbb{C}^d)}^2=\int_{\mathbb{R}^d}\|f(x)\|_2^2\,\mathrm{d}^dx \\
        &= \frac{1}{2}\int_{\mathbb{R}^d}\|k\mathcal{F}[\phi](k)\|_2^2\,\mathrm{d}^dk \\
        \braket{\hat{T}}_\Phi &= \sum_{\phi\in\Phi}\braket{\hat{T}}_\phi
    \end{aligned}
$$

With the last formula as new definition, it is now well defined for all $\phi\in L^2(\mathbb{R}^d, \mathbb{K})$ and $\Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)$.

Following from that is the set of possible kinetic energies and its patched infimum

!!! tip "Kinetic energy"

    $$
        \begin{aligned}
            \mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)_P &= \left\{\braket{\hat{T}}_\Phi \mid \Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)_P\right\} \\
            T(\mathbb{R}^d, \mathbb{K}, N)_P &= \inf\mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)_P\cup\{\infty\}
        \end{aligned}
    $$

The [challenge](../challenge.md) may be claimed as partially solved if an **efficient** algorithm or even an explicit expression for

$$
    T(\mathbb{R}, \mathbb{R}, 2)[n]_\perp^S = ?
$$

is found.
