# One Complex Orbital

## Objective

Two real orthonormal wavefunctions of degree $D$

$$
    \phi_1(x)=\sum_{j=0}^D(\phi_1)_jh_j(x) \qquad \phi_2(x)=\sum_{j=0}^D(\phi_2)_jh_j(x) \qquad \braket{\phi_k|\phi_l}=\delta_{kl}
$$

are hidden and only their density $n=\phi_1^2+\phi_2^2$ is known. What are the possible kinetic energies?

This chapter answers it for every $D$ at once.

## Approach

Pack both real wavefunctions into a single complex one:

$$
    r = \phi_1+i\phi_2
$$

It carries density and orthonormality in two short equations.

!!! tip "Equivalence"

    $$
        n=\phi_1^2+\phi_2^2 \ \Leftrightarrow \ n=|r|^2 \qquad\qquad \braket{\phi_k|\phi_l}=\delta_{kl} \ \Leftrightarrow \ \int_\mathbb{R}|r(x)|^2\,\mathrm{d}x=2 \ \land \ \int_\mathbb{R}r(x)^2\,\mathrm{d}x=0
    $$

??? note "Proof"

    $\phi_1$ and $\phi_2$ are real, so $|r|^2=\phi_1^2+\phi_2^2$. Integrated:
    
    $$
        \int_\mathbb{R}|r(x)|^2\,\mathrm{d}x = \|\phi_1\|^2+\|\phi_2\|^2
    $$
    
    And without the absolute value:
    
    $$
        \begin{aligned}
            &\int_\mathbb{R}r(x)^2\,\mathrm{d}x &&\mid r=\phi_1+i\phi_2 \\
            &= \int_\mathbb{R}\phi_1(x)^2-\phi_2(x)^2+2i\phi_1(x)\phi_2(x)\,\mathrm{d}x \\
            &= \|\phi_1\|^2-\|\phi_2\|^2+2i\braket{\phi_1|\phi_2}
        \end{aligned}
    $$
    
    The real part vanishes exactly when both norms are equal, the imaginary part exactly when the wavefunctions are orthogonal. With $\|\phi_1\|^2+\|\phi_2\|^2=2$ both norms are $1$.

!!! warning "Tripping hazard"

    It is $\int r^2$ and not $\int|r|^2=\braket{r|r}$. No complex conjugation.

## Rotations

Rotating the two wavefunctions into each other multiplies $r$ by a phase, flipping the sign of $\phi_2$ conjugates it:

$$
    \begin{aligned}
        \begin{pmatrix}
            \phi_1 \\
            \phi_2
        \end{pmatrix} &\mapsto \begin{pmatrix}
            \cos c & -\sin c \\
            \sin c & \cos c
        \end{pmatrix}\begin{pmatrix}
            \phi_1 \\
            \phi_2
        \end{pmatrix} & &\Leftrightarrow & r &\mapsto e^{ic}r \\
        \phi_2 &\mapsto -\phi_2 & &\Leftrightarrow & r &\mapsto r^*
    \end{aligned}
$$

Neither changes density, orthonormality or kinetic energy ([Unitary invariance](../../immediate_deductions.md#unitary-invariance)). So $r$ only matters up to a phase and conjugation.

## As vectors

With the coefficient vector

$$
    \vec{u} = \vec{\phi_1}+i\vec{\phi_2} \in \mathbb{C}^{D+1}
$$

everything from the previous chapters is short:

| | |
|---|---|
| density matrix | $\rho=\Re\,\vec{u}\vec{u}^\dagger$ |
| kinetic energy | $\braket{\hat{T}}=\vec{u}^\dagger T\vec{u}$ |
| normalisation | $\vec{u}^\dagger\vec{u}=2$ |
| orthonormality | $\vec{u}^T\vec{u}=0$ |

??? note "Proof"

    $$
        \begin{aligned}
            &\vec{u}\vec{u}^\dagger &&\mid \vec{u}=\vec{\phi_1}+i\vec{\phi_2} \\
            &= \underbrace{\vec{\phi_1}\vec{\phi_1}^T+\vec{\phi_2}\vec{\phi_2}^T}_\rho+i\left(\vec{\phi_2}\vec{\phi_1}^T-\vec{\phi_1}\vec{\phi_2}^T\right)
        \end{aligned}
    $$
    
    The imaginary part is antisymmetric and $T$ is symmetric, so it doesn't contribute to $\vec{u}^\dagger T\vec{u}=\text{tr}\,\vec{u}\vec{u}^\dagger T=\text{tr}\,\rho T$. The last two rows are the equivalence from above, as the $h_j$ are real and orthonormal.

The conditions rank $2$, $\rho^2=\rho$ and $\text{tr}\,\rho=2$ on a real matrix became one complex equation on a complex vector.

!!! note "Counting"

    $\vec{u}$ has $2(D+1)$ real parameters. Normalisation takes one, orthonormality two and the irrelevant phase another one. That leaves $2D-2$, the dimension of the set of two dimensional planes in $D+1$ dimensions.

## Connection to the preimage

In [Preimage - Density & Orthonormality](../../preimage/density_and_orthonormality/preimage.md#solution) the two wavefunctions had the form $\sqrt{n}\cos\alpha$, $\sqrt{n}\sin\alpha$. That is the polar form of $r$:

$$
    r = \sqrt{n}\,e^{i\alpha} \qquad \int_\mathbb{R}r(x)^2\,\mathrm{d}x = \int_\mathbb{R}n(x)e^{2i\alpha(x)}\,\mathrm{d}x = 0
$$

There the angle $\alpha$ was a free function. Here $r$ is a Gaussian times a polynomial, and the [next page](root_flipping.md) shows that this leaves only finitely many angles.
