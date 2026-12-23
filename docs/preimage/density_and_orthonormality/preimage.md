# Preimage

## Objective

For a density $n$ find a better way to describe the set of all possible underlying orthonormal ensembles

$$
    \mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp = \left\{\Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n] \mid P_\perp(\Phi)\right\}
$$

especially for two particles.

## Approach

From [Density Preimage](../density/preimage.md) the form is already known

$$
    \phi_k(x) = \sqrt{n(x)}u_k(x) \qquad u:\mathbb{R}^d\to S(\mathbb{K}^N) \ \text{measurable}
$$

and must further be restricted by orthonormality $P_\perp(\Phi)$. Plugging the known form into the condition:

$$
    \begin{aligned}
        &P_\perp(\Phi) &&\mid P_\perp(\Phi) \ \Leftrightarrow \ \bigwedge_{kl}\braket{\phi_k|\phi_l}_{L^2(\mathbb{R}^d, \mathbb{K})}=\delta_{kl} \\
        &\Leftrightarrow \braket{\phi_k|\phi_l}_{L^2(\mathbb{R}^d, \mathbb{K})}=\delta_{kl} \ \forall k, l &&\mid \braket{f|g}_{L^2(\mathbb{R}^d, \mathbb{K})}=\int_{\mathbb{R}^d}f(x)^*g(x)\,\mathrm{d}^dx \\
        &\Leftrightarrow \int_{\mathbb{R}^d}\phi_k(x)^*\phi_l(x)\,\mathrm{d}^dx=\delta_{kl} \ \forall k, l &&\mid \phi_k=\sqrt{n}u_k, \ \sqrt{n}\in\mathbb{R}_0^+ \\
        &\Leftrightarrow \int_{\mathbb{R}^d}n(x)u_l(x)u_k(x)^*\,\mathrm{d}^dx=\delta_{lk} \ \forall k, l &&\mid \left(uu^\dagger\right)_{lk}=u_lu_k^* \\
        &\Leftrightarrow \int_{\mathbb{R}^d}n(x)u(x)u(x)^\dagger\,\mathrm{d}^dx=1
    \end{aligned}
$$

where $1$ is the $N\times N$ identity. Its trace is the normalisation of the density

$$
    \begin{aligned}
        &N &&\mid N=\text{tr}\,1 \\
        &= \text{tr}\,1 &&\mid 1=\int_{\mathbb{R}^d}n(x)u(x)u(x)^\dagger\,\mathrm{d}^dx \\
        &= \text{tr}\int_{\mathbb{R}^d}n(x)u(x)u(x)^\dagger\,\mathrm{d}^dx &&\mid \text{tr} \ \text{linear} \\
        &= \int_{\mathbb{R}^d}n(x)\,\text{tr}\,u(x)u(x)^\dagger\,\mathrm{d}^dx &&\mid \text{tr}\,uu^\dagger=u^\dagger u=\|u\|_2^2=1 \\
        &= \int_{\mathbb{R}^d}n(x)\,\mathrm{d}^dx
    \end{aligned}
$$

as already known from [Squiggly Relations - Density & orthonormality](../squiggly_relations.md#density-orthonormality).

Dividing by $N$ gives a nice interpretation: the internal state $u(x)u(x)^\dagger$, averaged with the probability $\frac{n}{N}$, must be maximally mixed ($\frac{1}{N}$).

### Two particles

For two particles the internal state can be written as a real unit vector with phases ([Density Preimage - Spheres](../density/preimage.md#spheres))

$$
    u = \begin{pmatrix}
        e^{i\theta_1}\cos\alpha \\
        e^{i\theta_2}\sin\alpha
    \end{pmatrix} \qquad \theta_1, \theta_2, \alpha:\mathbb{R}^d\to\mathbb{R} \ \text{measurable}
$$

and the condition becomes

$$
    \int_{\mathbb{R}^d}n(x)\begin{pmatrix}
        \cos^2\alpha(x) & e^{-i\Delta\theta(x)}\cos\alpha(x)\sin\alpha(x) \\
        e^{i\Delta\theta(x)}\cos\alpha(x)\sin\alpha(x) & \sin^2\alpha(x)
    \end{pmatrix}\,\mathrm{d}^dx = 1 \qquad \Delta\theta=\theta_2-\theta_1
$$

#### Normalisations

The two *normalisation* requirements (diagonal) are equivalent due to the normalisation of $n$:

$$
    \begin{aligned}
        &\int_{\mathbb{R}^d}n(x)\cos^2\alpha(x)\,\mathrm{d}^dx=1 &&\mid \cos^2\alpha=\frac{1+\cos2\alpha}{2} \\
        &\Leftrightarrow \frac{1}{2}\int_{\mathbb{R}^d}n(x)\,\mathrm{d}^dx+\frac{1}{2}\int_{\mathbb{R}^d}n(x)\cos2\alpha(x)\,\mathrm{d}^dx=1 &&\mid \int_{\mathbb{R}^d}n(x)\,\mathrm{d}^dx=2 \\
        &\Leftrightarrow \int_{\mathbb{R}^d}n(x)\cos2\alpha(x)\,\mathrm{d}^dx=0 &&\mid \cos2\alpha=1-2\sin^2\alpha \\
        &\Leftrightarrow \int_{\mathbb{R}^d}n(x)\,\mathrm{d}^dx-2\int_{\mathbb{R}^d}n(x)\sin^2\alpha(x)\,\mathrm{d}^dx=0 &&\mid \int_{\mathbb{R}^d}n(x)\,\mathrm{d}^dx=2 \\
        &\Leftrightarrow \int_{\mathbb{R}^d}n(x)\sin^2\alpha(x)\,\mathrm{d}^dx=1
    \end{aligned}
$$

#### Orthogonalisation

The *orthogonalisation* requirement (off-diagonal, the two entries are complex conjugates of each other) can be brought into similar form:

$$
    \begin{aligned}
        &\int_{\mathbb{R}^d}e^{i\Delta\theta(x)}n(x)\cos\alpha(x)\sin\alpha(x)\,\mathrm{d}^dx=0 &&\mid \cos\alpha\sin\alpha=\frac{\sin2\alpha}{2} \\
        &\Leftrightarrow \int_{\mathbb{R}^d}e^{i\Delta\theta(x)}n(x)\sin2\alpha(x)\,\mathrm{d}^dx=0
    \end{aligned}
$$

Leaving

$$
    \begin{array}{ll}
        \text{normalisation:} & \int_{\mathbb{R}^d}n(x)\cos2\alpha(x)\,\mathrm{d}^dx=0 \\
        \text{orthogonalisation:} & \int_{\mathbb{R}^d}e^{i\Delta\theta(x)}n(x)\sin2\alpha(x)\,\mathrm{d}^dx=0
    \end{array}
$$

#### Real orthonormalisation

For the real case $\theta_1=\theta_2=0$ this combines further neatly

$$
    \begin{aligned}
        &\int_{\mathbb{R}^d}n(x)\cos2\alpha(x)\,\mathrm{d}^dx=0 \ \land \ \int_{\mathbb{R}^d}n(x)\sin2\alpha(x)\,\mathrm{d}^dx=0 &&\mid z=0 \ \Leftrightarrow \ \Re z=0\land\Im z=0 \\
        &\Leftrightarrow \int_{\mathbb{R}^d}n(x)\cos2\alpha(x)\,\mathrm{d}^dx+i\int_{\mathbb{R}^d}n(x)\sin2\alpha(x)\,\mathrm{d}^dx=0 &&\mid \cos2\alpha+i\sin2\alpha=e^{2i\alpha} \\
        &\Leftrightarrow \int_{\mathbb{R}^d}n(x)e^{2i\alpha(x)}\,\mathrm{d}^dx=0
    \end{aligned}
$$

!!! tip "Nice"

    This is quite a nice little result.

## Rotations

A constant unitary transformation $U\in U(N)$ ($U\in O(N)$ for $\mathbb{K}=\mathbb{R}$) of the ensemble, $u\mapsto Uu$, stays in the set and doesn't change the kinetic energy ([Unitary invariance](../../immediate_deductions.md#unitary-invariance)):

$$
    \Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp \ \Rightarrow \ U\Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp, \ \braket{\hat{T}}_{U\Phi}=\braket{\hat{T}}_\Phi
$$

??? note "Proof"

    $$
        \begin{aligned}
            &\|Uu\|_2 &&\mid U^\dagger U=1 \\
            &= \|u\|_2 \\
            &= 1 \\
            \\
            &\int_{\mathbb{R}^d}n(x)Uu(x)\left(Uu(x)\right)^\dagger\,\mathrm{d}^dx &&\mid (AB)^\dagger=B^\dagger A^\dagger, \ U \ \text{constant} \\
            &= U\int_{\mathbb{R}^d}n(x)u(x)u(x)^\dagger\,\mathrm{d}^dx\,U^\dagger &&\mid \int_{\mathbb{R}^d}n(x)u(x)u(x)^\dagger\,\mathrm{d}^dx=1 \\
            &= UU^\dagger \\
            &= 1
        \end{aligned}
    $$

For two real particles these are the rotations $\alpha\mapsto\alpha+c$, $c\in\mathbb{R}$, and the constraint survives them:

$$
    \begin{aligned}
        &\int_{\mathbb{R}^d}n(x)e^{2i(\alpha(x)+c)}\,\mathrm{d}^dx \\
        &= e^{2ic}\int_{\mathbb{R}^d}n(x)e^{2i\alpha(x)}\,\mathrm{d}^dx &&\mid \int_{\mathbb{R}^d}n(x)e^{2i\alpha(x)}\,\mathrm{d}^dx=0 \\
        &= e^{2ic}\cdot0 \\
        &= 0
    \end{aligned}
$$

## Solution

!!! tip "Ensembles"

    $$
        \mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp = \begin{cases}
            \left\{\sqrt{n}\left\{u_k\right\}_{k=1}^N \mid u:\mathbb{R}^d\to S(\mathbb{K}^N) \ \text{measurable}, \ \int_{\mathbb{R}^d}n(x)u(x)u(x)^\dagger\,\mathrm{d}^dx=1\right\} & \|n\|_{L^1(\mathbb{R}^d, \mathbb{R}_0^+)}=N \\
            \{\} & \|n\|_{L^1(\mathbb{R}^d, \mathbb{R}_0^+)}\neq N
        \end{cases}
    $$
    
    with the two particle sub cases ($\|n\|_{L^1(\mathbb{R}^d, \mathbb{R}_0^+)}=2$)
    
    $$
        \begin{aligned}
            \mathbf{\Phi}(\mathbb{R}^d, \mathbb{C}, 2)[n]_\perp &= \left\{\sqrt{n}\begin{Bmatrix}
                e^{i\theta_1}\cos\alpha, \\
                e^{i\theta_2}\sin\alpha
            \end{Bmatrix} \mid \theta_1, \theta_2, \alpha:\mathbb{R}^d\to\mathbb{R} \ \text{measurable}, \ \int_{\mathbb{R}^d}n\cos2\alpha\,\mathrm{d}^dx=\int_{\mathbb{R}^d}e^{i(\theta_2-\theta_1)}n\sin2\alpha\,\mathrm{d}^dx=0\right\} \\
            \mathbf{\Phi}(\mathbb{R}^d, \mathbb{R}, 2)[n]_\perp &= \left\{\sqrt{n}\begin{Bmatrix}
                \cos\alpha, \\
                \sin\alpha
            \end{Bmatrix} \mid \alpha:\mathbb{R}^d\to\mathbb{R} \ \text{measurable}, \ \int_{\mathbb{R}^d}n(x)e^{2i\alpha(x)}\,\mathrm{d}^dx=0\right\}
        \end{aligned}
    $$
    
    and the single particle case $\int_{\mathbb{R}^d}n(x)u(x)u(x)^\dagger\,\mathrm{d}^dx=\int_{\mathbb{R}^d}n(x)\,\mathrm{d}^dx=1$ from [Single Particle Again](../single_particle_again.md#preimage).

??? note "Proof"

    - $\|n\|_{L^1(\mathbb{R}^d, \mathbb{R}_0^+)}=N$: Restrict the elements of [Density Preimage](../density/preimage.md#solution) by the equivalence chains above.
    - $\|n\|_{L^1(\mathbb{R}^d, \mathbb{R}_0^+)}\neq N$: See [Squiggly Relations - Density & orthonormality](../squiggly_relations.md#density-orthonormality).

That the sets for $\|n\|_{L^1(\mathbb{R}^d, \mathbb{R}_0^+)}=N$ are never empty is shown in [Explicit Construction](explicit_construction.md).

So the inverse problem for two real particles has been reduced from two orthonormal functions to a single angle function $\alpha$ with a single complex constraint. Great.
