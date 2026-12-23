# Root Flipping

## Approach

The [polynomial parts](../products/oh_look_a_polynomial.md) of the wavefunctions combine to the one of $r$:

$$
    r(x) = \frac{e^{-\frac{x^2}{2}}}{\sqrt[4]{\pi}}p_r(x) \qquad p_r=p_{\phi_1}+ip_{\phi_2}\in\mathbb{C}[X]
$$

and the one of the density is its absolute square

$$
    n(x) = \frac{e^{-x^2}}{\sqrt{\pi}}p_n(x) \qquad p_n(x)=|p_r(x)|^2 \qquad x\in\mathbb{R}
$$

Now factorise. Let $c$ be the leading coefficient and $\zeta_1, \dots, \zeta_D$ the zeros of $p_r$ (let it have degree exactly $D$ for now):

$$
    \begin{aligned}
        &p_n(x) &&\mid p_n=|p_r|^2 \\
        &= |p_r(x)|^2 &&\mid p_r(x)=c\prod_{j=1}^D(x-\zeta_j) \\
        &= |c|^2\prod_{j=1}^D|x-\zeta_j|^2 &&\mid x\in\mathbb{R} \\
        &= |c|^2\prod_{j=1}^D(x-\zeta_j)(x-\zeta_j^*)
    \end{aligned}
$$

The zeros of $p_n$ are the zeros of $p_r$ together with their complex conjugates. $p_n$ is known, so its $D$ pairs

$$
    z_j=a_j+ib_j, \ z_j^*=a_j-ib_j \qquad b_j\geq0
$$

are known as well. The only thing the density doesn't tell is **which one of each pair belongs to $p_r$**.

## Solution

!!! tip "Candidates"

    Every $r$ with density $n$ is, up to a phase, one of
    
    $$
        r_\varepsilon(x) = \frac{e^{-\frac{x^2}{2}}}{\sqrt[4]{\pi}}p_\varepsilon(x) \qquad p_\varepsilon(x) = |c|\prod_{j=1}^D\left(x-a_j-i\varepsilon_jb_j\right) \qquad \varepsilon\in\{-1, +1\}^D
    $$
    
    and every one of them has the density $n$. $\varepsilon$ and $-\varepsilon$ are conjugates of each other and therefore the same ensemble. This leaves at most
    
    $$
        2^{D-1}
    $$
    
    ensembles.

Going from one candidate to another *flips* zeros across the real axis. On the real axis a flip can't be seen: $|x-\zeta|=|x-\zeta^*|$ for $x\in\mathbb{R}$.

!!! warning "Not orthonormal yet"

    The candidates have the right density, but only $\int|r_\varepsilon|^2=2$ is guaranteed. $\int r_\varepsilon^2=0$ still has to be checked. This is the [Pauli Test](pauli_test.md).

## Remarks

- **Real zeros.** A real zero of $p_n$ is a double zero ($z_j=z_j^*$), there is nothing to flip. With only $m\geq1$ non-real pairs there are at most $2^{m-1}$ ensembles.
- **The density knows the degree.** $\deg p_r=\frac{1}{2}\deg p_n$. A density of degree $2d$ has the same candidates in every basis with $D\geq d$ and none at all for $D<d$. Enlarging the basis doesn't add ensembles to a density, it adds densities.
- **The angle is quantised.** In polar form $r_\varepsilon=\sqrt{n}e^{i\alpha_\varepsilon}$ with $\alpha_\varepsilon=\arg p_\varepsilon$. The free function $\alpha$ of the [preimage](../../preimage/density_and_orthonormality/preimage.md#solution) became $D$ signs.
- **Known elsewhere.** Reconstructing a complex function from its absolute value is [phase retrieval](https://en.wikipedia.org/wiki/Phase_retrieval), and flipping zeros is its classical ambiguity. The candidates are also the real rank $2$ matrices $\rho\succeq0$ with density $n$, a part of the [Gram spectrahedron](https://arxiv.org/abs/1608.00234) of $p_n$.
