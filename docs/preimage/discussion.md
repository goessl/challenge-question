# Discussion

## Snapshot

For a density $n\neq0$ with $\|n\|_{L^1(\mathbb{R}^d, \mathbb{R}_0^+)}=N\in\mathbb{N}^+$ and $T_W[n]<\infty$ the preimage chapter found:

| Restriction | $\mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)_P$ | $T(\mathbb{R}^d, \mathbb{K}, N)_P$ | Page |
| --- | --- | --- | --- |
| none | $[0, \infty]$ | $0$ | [Squiggly Relations](squiggly_relations.md#first-result) |
| $\perp$ | $]0, \infty]$ | $0$ | [Orthonormality](orthonormality/preimage.md#solution) |
| $[n]$ | $[T_W[n], \infty]$, real $N=1$: $\{T_W[n], \infty\}$ | $T_W[n]$ | [Density](density/kinetic_energy.md#sets) |
| $[n]_\perp$, $\mathbb{K}=\mathbb{C}$ | $[T_\perp, \infty]$ | $T_\perp=\min$ | [Density & Orthonormality](density_and_orthonormality/kinetic_energy.md#sets) |
| $[n]_\perp$, $\mathbb{K}=\mathbb{R}$, $N=2$ | $\supseteq\{T_\perp\}\cup[T_c, \infty]$, $d=1$: $\cup[T_\text{sym}, \infty]$ | $T_\perp=\min$ | [Density & Orthonormality](density_and_orthonormality/kinetic_energy.md#sets) |
| $[n]_\perp^S$, $\mathbb{K}=\mathbb{R}$, $N=2$ | critical values of $\braket{\hat{T}}$, ? | $T_\perp$ (formally) | [Schrödinger](schroedinger/preimage.md#euler-lagrange) |
| $[n]_\perp^{S_0}$ | $\subseteq\{T_\perp\}$ | $T_\perp$ if not empty | [Ground State](schroedinger/ground_state.md#solution) |

with $T_\perp=T(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp$ in

$$
    T_W[n]+\frac{N-1}{4}\lambda_1[n] \leq T_\perp \leq T_c = T_W[n]+\frac{\pi^2(N^2-1)}{6N^2}\int_\mathbb{R}m(t)^3\,\mathrm{d}t \leq \left(1+\frac{\pi^2(N^2-1)}{3}\right)T_W[n]
$$

## Constrained search

So we've found that there may be multiple ensembles with different kinetic energies and the same particle density, and that for ground states the physical one is the one with the lowest kinetic energy ([Ground State](schroedinger/ground_state.md)).

This is precisely [Levy/Levy-Lieb(?)](https://physics.stackexchange.com/questions/69618/constrained-search-formulation-of-dft-by-levy-or-by-levy-lieb) constrained search ([Levy (1979)](https://doi.org/10.1073/pnas.76.12.6062), [Lieb (1983)](https://doi.org/10.1002/qua.560240302)) for the non-interacting kinetic energy:

$$
    T(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp = \min\left\{\braket{\hat{T}}_\Phi \mid \Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp\right\}
$$

which is a functional of $n$ alone again.

We've *found* all valid canditates. We just have to pick the correct one: the minimum.

## Refinement of the previous results

Applying this to the [kinetic energy elements](density_and_orthonormality/kinetic_energy.md#elements) of two real particles gives

$$
    \begin{aligned}
        T(\mathbb{R}, \mathbb{R}, 2)[n]_\perp &= \min_\alpha\left(\frac{1}{8}\int_\mathbb{R}\frac{n'(x)^2}{n(x)}+4n(x)\alpha'(x)^2\,\mathrm{d}x\right) \\
        &= T_W[n]+\frac{1}{2}\min_\alpha\int_\mathbb{R}n(x)\alpha'(x)^2\,\mathrm{d}x
    \end{aligned} \qquad \alpha:\mathbb{R}\to\mathbb{R}, \ \int_\mathbb{R}n(x)e^{2i\alpha(x)}\,\mathrm{d}x=0
$$

A constant $\alpha$ would minimise the second term, but it cannot satisfy the constraint, as $\int_\mathbb{R}n(x)e^{2i\alpha}\,\mathrm{d}x=2e^{2i\alpha}\neq0$.

Geometrically it is the lightest [closed curve](density_and_orthonormality/closed_curves.md) of length $2$ under the weighted bending energy $\frac{1}{8}\int_0^2\tilde{n}(t)^2\kappa(t)^2\,\mathrm{d}t$, and its angle solves the [Euler-Lagrange](schroedinger/preimage.md#euler-lagrange) equation

$$
    \left(n\alpha'\right)'=\varepsilon n\sin2\alpha
$$

a pendulum with a position dependent mass $n$, together with the constraint that fixes the unknown $\varepsilon$.

## Adapting the approach

Minimising over all $\alpha:\mathbb{R}\to\mathbb{R}$ is an infinite dimensional problem. For that we will restrict the wavefunctions to a finite basis in the next part [Going Vectorial](../going_vectorial/choosing_a_basis.md).

!!! question "Kinetic energy spectrum"

    Scanning through all admissible $\alpha$ produces a whole spectrum of kinetic energies containing the genuine $T$ as its minimum. For complex wavefunctions it is the interval $[T, \infty]$, for real ones it is open whether the gap between $T$ and $T_c$ is filled ([Kinetic Energy - Sets](density_and_orthonormality/kinetic_energy.md#sets)).
    
    Does the space of angles $\alpha$ have a natural measure? If so, does the induced distribution of kinetic energies carry any interesting information? Maybe there is even a simple transformation.

!!! question "Real vs. complex"

    Is $T(\mathbb{R}, \mathbb{R}, 2)[n]_\perp=T(\mathbb{R}, \mathbb{C}, 2)[n]_\perp$, i.e. is the lightest closed space curve always planar ([Closed Curves - Complex particles](density_and_orthonormality/closed_curves.md#complex-particles))? For the harmonic oscillator density both are $1$ ([Ground State](schroedinger/ground_state.md#examples)).

!!! question "Explicit solution"

    Is there a closed form for the minimiser of the weighted elastica, at least for special densities beyond ground states of known potentials?
