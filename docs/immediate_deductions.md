# Immediate Deductions

## Density norm

All particles must be somewhere.

$$
    \begin{aligned}
        &\int_\mathbb{R}n(x)\,\mathrm{d}x &&\mid n(x)=\sum_{k=1}^N|\phi_k(x)|^2 \\
        &= \int_\mathbb{R}\sum_{k=1}^N|\phi_k(x)|^2\,\mathrm{d}x \\
        &= \sum_{k=1}^N\int_\mathbb{R}|\phi_k(x)|^2\,\mathrm{d}x &&\mid \|\phi_k\|^2=1 \\
        &= \sum_{k=1}^N1 \\
        &= N
    \end{aligned}
$$

## Partial integration

More pleasant integral for $T$.

$$
    \begin{aligned}
        \braket{\hat{T}} &= -\frac{1}{2}\int_\mathbb{R}\sum_{k=1}^N\phi_k^*(x)\phi_k''(x)\,\mathrm{d}x \\
        &= -\frac{1}{2}\sum_{k=1}^N\int_\mathbb{R}\phi_k^*(x)\phi_k''(x)\,\mathrm{d}x &&\mid \text{p.I.} \\
        &= -\frac{1}{2}\sum_{k=1}^N\left(\phi_k^*\phi_k'\mid_\mathbb{R}-\int_\mathbb{R}|\phi_k'(x)|^2\,\mathrm{d}x\right) &&\mid \phi_k(\pm\infty)=\phi_k'(\pm\infty)=0 \\
        &= +\frac{1}{2}\sum_{k=1}^N\|\phi_k'\|^2
    \end{aligned}
$$

!!! danger "Restriction"

    $\phi_k(\pm\infty)=\phi_k'(\pm\infty)=0$ only for $\phi_k\in\mathcal{S}(\mathbb{R})$ but not always in $L^2(\mathbb{R})$!

## Complex wavefunctions

The bounded eigenstates of such a simple one dimensional potential problem without a magnetic field can always be choosen real, therefore the complex case is not considered if not needed.

## Time filters by kinetic energy

For a fixed density $n$ the total energy is

$$
    \begin{aligned}
        \braket{\hat{E}} &= \text{tr}\,\hat{\rho}\hat{H} &&\mid \hat{H}=\hat{T}+\hat{V} \\
        &= \text{tr}\,\hat{\rho}\left(\hat{T}+\hat{V}\right) \\
        &= \text{tr}\,\hat{\rho}\hat{T}+\text{tr}\,\hat{\rho}\hat{V} &&\mid \text{tr}\,\hat{\rho}\hat{A}=\braket{\hat{A}} \\
        &= \braket{\hat{T}}+\text{tr}\,\hat{\rho}\hat{V} &&\mid \hat{V}=\int_\mathbb{R}V(x)\ket{x}\bra{x}\,\mathrm{d}x \\
        &= \braket{\hat{T}}+\text{tr}\,\hat{\rho}\int_\mathbb{R}V(x)\ket{x}\bra{x}\,\mathrm{d}x \\
        &= \braket{\hat{T}}+\int_\mathbb{R}V(x)\text{tr}\,\hat{\rho}\ket{x}\bra{x}\,\mathrm{d}x &&\mid \text{tr}\,\hat{A}\ket{\psi}\bra{\psi}=\braket{\psi|\hat{A}|\psi} \\
        &= \braket{\hat{T}}+\int_\mathbb{R}V(x)\braket{x|\hat{\rho}|x}\,\mathrm{d}x &&\mid \braket{x|\hat{\rho}|x}=n(x) \\
        &= \braket{\hat{T}}+\int_\mathbb{R}V(x)n(x)\,\mathrm{d}x
    \end{aligned}
$$

This means: if there are multiple ensembles $\left\{\phi_k\right\}$ yielding the same density $n$, the selection which one will manifest physically, is purely determined by the kinetic energy functional, that favours the ensemble with the lowest kinetic energy.

## Unitary invariance

The density operator $\hat{\rho}$ and therefore observables $\hat{A}$ are invariant over unitary changes on the ensemble:

$$
    \begin{aligned}
        \hat{\rho}_\psi &= \sum_k\ket{\psi_k}\bra{\psi_k} &&\mid \sum_jv_jv_j^\dagger=\text{tr}\,\vec{v}\vec{v}^\dagger \\
        &= \text{tr}\,\begin{pmatrix}
            \ket{\psi_1} \\
            \ket{\psi_2} \\
            \vdots
        \end{pmatrix}\begin{pmatrix}
            \ket{\psi_1} \\
            \ket{\psi_2} \\
            \vdots
        \end{pmatrix}^\dagger &&\mid \begin{pmatrix}
            \ket{\psi_1} \\
            \ket{\psi_2} \\
            \vdots
        \end{pmatrix} = U\begin{pmatrix}
            \ket{\phi_1} \\
            \ket{\phi_2} \\
            \vdots
        \end{pmatrix} \\
        &= \text{tr}\,U\begin{pmatrix}
            \ket{\phi_1} \\
            \ket{\phi_2} \\
            \vdots
        \end{pmatrix}\left(U\begin{pmatrix}
            \ket{\phi_1} \\
            \ket{\phi_2} \\
            \vdots
        \end{pmatrix}\right)^\dagger \\
        &= \text{tr}\,U\begin{pmatrix}
            \ket{\phi_1} \\
            \ket{\phi_2} \\
            \vdots
        \end{pmatrix}\begin{pmatrix}
            \ket{\phi_1} \\
            \ket{\phi_2} \\
            \vdots
        \end{pmatrix}^\dagger U^\dagger &&\mid \text{tr}\,ABC = \text{tr}\,CAB \\
        &= \text{tr}\,U^\dagger U\begin{pmatrix}
            \ket{\phi_1} \\
            \ket{\phi_2} \\
            \vdots
        \end{pmatrix}\begin{pmatrix}
            \ket{\phi_1} \\
            \ket{\phi_2} \\
            \vdots
        \end{pmatrix}^\dagger &&\mid U^\dagger U=1 \\
        &= \text{tr}\,\begin{pmatrix}
            \ket{\phi_1} \\
            \ket{\phi_2} \\
            \vdots
        \end{pmatrix}\begin{pmatrix}
            \ket{\phi_1} \\
            \ket{\phi_2} \\
            \vdots
        \end{pmatrix}^\dagger &&\mid \sum_jv_jv_j^\dagger=\text{tr}\,\vec{v}\vec{v}^\dagger \\
        &= \sum_k\ket{\phi_k}\bra{\phi_k} \\
        &= \hat{\rho}_\phi
    \end{aligned}
$$

This means that all ensembles, that can be reached by a unitary transformation, have the same density operator $\hat{\rho}$ and yield the same measurements

$$
    \braket{\hat{A}}_\psi = \text{tr}\,\hat{\rho}_\psi\hat{A} = \text{tr}\,\hat{\rho}_\phi\hat{A} = \braket{\hat{A}}_\phi
$$

### Plane invariance for two real particles

For two particles this means that rotations within the plane they span don't change the density nor kinetic energy.

#### Explicit proof

Let there be an orthonormal pair of real wavefunctions $\phi_1, \phi_2$. All orthonormal pairs of real wavefunctions within this plane reachable by rotation

$$
    \begin{aligned}
        \ket{\psi_1} &= \cos\varphi\ket{\phi_1}-\sin\varphi\ket{\phi_2} \\
        \ket{\psi_2} &= \sin\varphi\ket{\phi_1}+\cos\varphi\ket{\phi_2}
    \end{aligned}
$$

have the same density

$$
    \begin{aligned}
        \hat{\rho}_\psi &= \ket{\psi_1}\bra{\psi_1}+\ket{\psi_2}\bra{\psi_2} \\
        &= \left(\cos\varphi\ket{\phi_1}-\sin\varphi\ket{\phi_2}\right)\left(\cos\varphi\bra{\phi_1}-\sin\varphi\bra{\phi_2}\right) \\
        &\qquad +\left(\sin\varphi\ket{\phi_1}+\cos\varphi\ket{\phi_2}\right)\left(\sin\varphi\bra{\phi_1}+\cos\varphi\bra{\phi_2}\right) \\
        &= \cos^2\varphi\ket{\phi_1}\bra{\phi_1}-\cos\varphi\sin\varphi\ket{\phi_1}\bra{\phi_2}-\cos\varphi\sin\varphi\ket{\phi_2}\bra{\phi_1}+\sin^2\varphi\ket{\phi_2}\bra{\phi_2} \\
        &\qquad +\sin^2\varphi\ket{\phi_1}\bra{\phi_1}+\cos\varphi\sin\varphi\ket{\phi_1}\bra{\phi_2}+\cos\varphi\sin\varphi\ket{\phi_2}\bra{\phi_1}+\cos^2\varphi\ket{\phi_2}\bra{\phi_2} \\
        &= 1\ket{\phi_1}\bra{\phi_1}+0\ket{\phi_1}\bra{\phi_2}+0\ket{\phi_2}\bra{\phi_1}+1\ket{\phi_2}\bra{\phi_2} \\
        &= \ket{\phi_1}\bra{\phi_1}+\ket{\phi_2}\bra{\phi_2} \\
        &= \hat{\rho}_\phi
    \end{aligned}
$$

and yield the same measurements

$$
    \braket{\hat{A}}_\psi = \text{tr}\,\hat{\rho}_\psi\hat{A} = \text{tr}\,\hat{\rho}_\phi\hat{A} = \braket{\hat{A}}_\phi
$$

!!! danger "Converse"

    TODO: prove
    
    $$
        \left\{\ket{\phi_k}\right\}_{k=1}^N, \left\{\ket{\psi_k}\right\}_{k=1}^N \ \text{both orthonormal}, \ \hat{\rho}_\phi = \hat{\rho}_\psi \qquad \Rightarrow \qquad \exists U\in U(N) \mid \begin{pmatrix}
            \ket{\psi_1} \\
            \ket{\psi_2} \\
            \vdots
        \end{pmatrix} = U\begin{pmatrix}
            \ket{\phi_1} \\
            \ket{\phi_2} \\
            \vdots
        \end{pmatrix}
    $$
    
    would close the "Unitary invariance" from a $\Rightarrow$ to a $\Leftrightarrow$.
