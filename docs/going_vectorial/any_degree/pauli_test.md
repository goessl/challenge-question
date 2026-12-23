# Pauli Test

The [candidates](root_flipping.md#solution) all have the right density. Which ones are orthonormal?

## Defect

From [One Complex Orbital](one_complex_orbital.md#approach) we know that $\int r_\varepsilon^2=0$ has to hold. Name it:

$$
    A_\varepsilon = \int_\mathbb{R}r_\varepsilon(x)^2\,\mathrm{d}x = \frac{1}{\sqrt{\pi}}\int_\mathbb{R}e^{-x^2}p_\varepsilon(x)^2\,\mathrm{d}x = \vec{u}_\varepsilon^T\vec{u}_\varepsilon = \int_\mathbb{R}n(x)\prod_{j=1}^D\frac{x-a_j-i\varepsilon_jb_j}{x-a_j+i\varepsilon_jb_j}\,\mathrm{d}x
$$

The last form is $\int ne^{2i\alpha_\varepsilon}$ from the [preimage](../../preimage/density_and_orthonormality/preimage.md#real-orthonormalisation), as $e^{2i\alpha_\varepsilon}=\frac{p_\varepsilon}{p_\varepsilon^*}$ on the real axis.

## Occupations

What does it mean if $A_\varepsilon\neq0$?

!!! tip "Occupations"

    The density matrix $\rho_\varepsilon$ of a candidate has the eigenvalues
    
    $$
        1+\frac{|A_\varepsilon|}{2}, \quad 1-\frac{|A_\varepsilon|}{2}, \quad 0, \ \dots, \ 0
    $$

So a candidate with $A_\varepsilon\neq0$ puts more than one particle into one state. It has the right density and the right number of particles, but violates the [Pauli principle](https://en.wikipedia.org/wiki/Pauli_exclusion_principle).

??? note "Proof"

    With $M=\left(\vec{\phi_1}, \vec{\phi_2}\right)$ the density matrix is $\rho_\varepsilon=MM^T$. It has the same non-zero eigenvalues as
    
    $$
        \begin{aligned}
            &M^TM \\
            &= \begin{pmatrix}
                \|\phi_1\|^2 & \braket{\phi_1|\phi_2} \\
                \braket{\phi_1|\phi_2} & \|\phi_2\|^2
            \end{pmatrix} &&\mid \|\phi_1\|^2+\|\phi_2\|^2=2, \ A_\varepsilon=\|\phi_1\|^2-\|\phi_2\|^2+2i\braket{\phi_1|\phi_2} \\
            &= \begin{pmatrix}
                1 & 0 \\
                0 & 1
            \end{pmatrix}+\frac{1}{2}\begin{pmatrix}
                \Re A_\varepsilon & \Im A_\varepsilon \\
                \Im A_\varepsilon & -\Re A_\varepsilon
            \end{pmatrix}
        \end{aligned}
    $$
    
    and the last matrix has the eigenvalues $\pm|A_\varepsilon|$.

## Solution

!!! tip "All kinetic energies of a density"

    $$
        \mathcal{T}_D[n] = \left\{T_\varepsilon \mid \varepsilon\in\{-1, +1\}^D, \ A_\varepsilon=0\right\}
    $$
    
    with $T_\varepsilon$ from [Kinetic Energy](kinetic_energy.md).

For two real particles of any degree $D$ this is the complete answer, with at most $2^{D-1}$ elements. If no candidate passes, $n$ isn't the density of an orthonormal pair of degree $D$.

## How many pass?

$A_\varepsilon=0$ are two real equations, but there is nothing left to adjust: the density fixes everything except the signs. So

- a random density passes with none of its candidates. The densities of orthonormal pairs have $2D-2$ dimensions, two less than all normalised ones of degree $2D$.
- the density of an orthonormal pair passes with the pair itself. A second candidate would have to fulfill two more equations by accident.

| $D$ | candidates | passing, for the density of an orthonormal pair |
|---|---|---|
| 1 | 1 | 1, always ([Full Occupation](../degree_1/full_occupation.md)) |
| 2 | 2 | 1, always ([Orthonormal Complement](../degree_2/orthonormal_complement.md)) |
| 3 | 4 | almost always 1, but [two kinetic energies](../degree_3/t_splitting.md) are possible |
| $D\geq4$ | $2^{D-1}$ | 1 in all random tests ([Algorithm](algorithm.md#accuracy)), the accidents of degree 3 are contained |

So the kinetic energy of two particles is almost always determined by the density, and if it isn't, then the partner is always a flip.

!!! note "One complex particle"

    A single complex wavefunction with $|\phi|^2=n$ is the same problem without the Pauli test. All its candidates are allowed, so its kinetic energy is generally not unique.
