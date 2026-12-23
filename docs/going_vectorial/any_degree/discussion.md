# Discussion

## Snapshot

Two real particles of degree $D$:

| $D$ | [flips](root_flipping.md) | [splits](implicit_polynomials.md) | passing the [Pauli test](pauli_test.md) | different $\braket{\hat{T}}$ for one $n$, maximum |
|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 |
| 2 | 2 | 3 | 1 | 1 |
| 3 | 4 | 10 | almost always 1 | 2 |
| 4 | 8 | 35 | almost always 1 | [≥ 4](splitting.md#higher-degrees) |
| $D$ | $2^{D-1}$ | $\frac{1}{2}\binom{2D}{D}$ | almost always 1 (numerically) | ≥ $D$ for $D=4, 5, 6$ |

## Finite vs. infinite

The answers of this chapter and of the [preimage](../../preimage/discussion.md) seem to contradict each other: here the kinetic energy of a density is almost always unique, there it is almost never.

Both are true. In a finite basis the angle $\alpha$ is the argument of a polynomial and only $2^{D-1}$ choices exist. In $L^2(\mathbb{R})$ it is free. The [test](algorithm.md#test-at-degree-10) shows how one becomes the other: close to every density there are densities of other flips with completely different kinetic energies. As long as the density is exactly known they can be told apart. The more degrees are allowed, the more flips there are and the closer they come.

So the uniqueness is a property of the finite basis and of exact densities. For approximated ones additional information is needed, e.g. that the ensemble is the [ground state](../../preimage/schroedinger/ground_state.md) and therefore has the minimal kinetic energy.

## Open questions

!!! question "Splitting"

    Up to $D$ kinetic energies for one density were [found](splitting.md#higher-degrees) in the degrees 4 to 6. Is $D$ the maximum? And can the maximum of two in degree 3 ([T Splitting](../degree_3/t_splitting.md#at-most-two)) also be derived from the zeros?

!!! question "Faster search"

    Is there a way to find the passing flip without trying all $2^{D-1}$? The logarithm of the integrand in $A_\varepsilon=\int ne^{2i\alpha_\varepsilon}$ is linear in the signs, but the integral isn't.

!!! question "Inexact densities"

    Can the selection be made robust? [Tried](selection_test.ipynb): scores, renormalisation and fusion of the flips don't make $\braket{\hat{T}}$ converge. For ground states searching the potential instead does. What about excited states?

!!! question "More particles"

    Packing two real wavefunctions into one complex one only works for exactly two. What replaces it for three?
