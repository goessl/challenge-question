# Implicit Polynomials

In degree [2](../degree_2/orthonormal_complement.md) and [3](../degree_3/degree_3_-_almost_all_solutions.md) we were looking for polynomials $p(\vec{g}, T)=0$ that relate density and kinetic energy. With the zeros we can see where they come from.

## Splits

A flip divides the $2D$ zeros of $p_n$ into two halves, the zeros of $p_\varepsilon$ and those of $p_\varepsilon^*$. Both halves are conjugates of each other. Drop this restriction and allow every *split* into two halves $S$ and $S^c$ of $D$ zeros:

$$
    p_S(x)=\prod_{z\in S}(x-z) \qquad p_{S^c}(x)=\prod_{z\in S^c}(x-z) \qquad p_n=\lambda p_Sp_{S^c}
$$

with $\lambda$ the leading coefficient of $p_n$. Let $\vec{a}_S$ and $\vec{a}_{S^c}$ be their coefficients in the $h_j$ (Gaussian included).

!!! tip "Rank two matrices"

    The matrices
    
    $$
        \rho_S = \frac{\lambda}{2}\left(\vec{a}_S\vec{a}_{S^c}^T+\vec{a}_{S^c}\vec{a}_S^T\right)
    $$
    
    are **all** complex symmetric matrices of rank $\leq2$ with density $n$ (of degree $2D$). There are
    
    $$
        \frac{1}{2}\binom{2D}{D} = 1, \ 3, \ 10, \ 35, \ \dots
    $$
    
    of them, among them the $2^{D-1}=1, 2, 4, 8, \dots$ flips.

??? note "Proof"

    A symmetric matrix of rank $\leq2$ is a quadratic form that factorises into two linear ones over $\mathbb{C}$ (like $x^2+y^2=(x+iy)(x-iy)$)
    
    $$
        \rho=\frac{1}{2}\left(\vec{a}\vec{b}^T+\vec{b}\vec{a}^T\right) \qquad \vec{a}, \vec{b}\in\mathbb{C}^{D+1}
    $$
    
    so its density is a product:
    
    $$
        \begin{aligned}
            &n(x) \\
            &= \sum_{ij}\rho_{ij}h_i(x)h_j(x) &&\mid \rho=\frac{1}{2}\left(\vec{a}\vec{b}^T+\vec{b}\vec{a}^T\right) \\
            &= \sum_ia_ih_i(x)\sum_jb_jh_j(x)
        \end{aligned}
    $$
    
    Therefore $p_n=p_ap_b$. Both factors have at most degree $D$ and together $2D$, so each of them takes exactly $D$ of the zeros. The other direction is the same calculation read backwards.

## The canonical polynomial

Every split has a "kinetic energy" $T_S=\text{tr}\,\rho_ST=\lambda\vec{a}_S^TT\vec{a}_{S^c}$. For flips it is the real one, for the others it is just a (generally complex) number. Collect them all:

!!! tip "Implicit polynomial"

    $$
        R_D(\vec{g}, T) = \prod_{S|S^c}\left(T-T_S\right)
    $$
    
    is monic in $T$ and a polynomial in $\vec{g}$, homogeneous of degree $\frac{1}{2}\binom{2D}{D}$ in $(\vec{g}, T)$.

??? note "Proof"

    Exchanging zeros only exchanges the splits, so the coefficients of $R_D$ are symmetric polynomials in the zeros of $p_n$. Those are polynomials in the elementary symmetric ones, which are the coefficients of $p_n$ divided by $\pm\lambda$.
    
    For the denominators: $p_S$ and $p_{S^c}$ contain every zero at most linearly, so $T_S$ is $\lambda$ times a polynomial that is at most linear in every single zero. The coefficient of $T^{M-k}$ is a sum of products of $k$ different $T_S$, so $\lambda^k$ times a symmetric polynomial of degree $\leq k$ in every single zero. Such a one has at most degree $k$ in the elementary symmetric ones, and $\lambda^k$ cancels all denominators. What remains is homogeneous of degree $k$ in the coefficients of $p_n$, which are linear in $\vec{g}$.

- $D=2$: Three splits, $R_2$ is cubic. It is the polynomial that was found by fitting for [unorthonormalised](../degree_3/actually_degree_2_again_first.md#unorthonormalised) wavefunctions, and it is proportional to $\det\rho(\vec{g}, T)$. Two of its roots are the flips. The third one is the split $\{z_1, z_1^*\}|\{z_2, z_2^*\}$, a matrix $\vec{v}\vec{v}^T-\vec{w}\vec{w}^T$ that isn't an ensemble.
- $D=3$: Ten splits. Four are flips, the other six are three pairs of complex conjugates. Written out, $R_3$ has up to $19448$ terms.

## No polynomial for the flips alone

It would be nice to have a smaller polynomial with just the $2^{D-1}$ flips as roots. There is none.

!!! tip "All or nothing"

    A polynomial $p(\vec{g}, T)$ with a flip as root for all densities of degree $2D$ has all $\frac{1}{2}\binom{2D}{D}$ splits as roots.

??? note "Proof"

    Follow the root $T_\varepsilon(\vec{g})$ while moving $\vec{g}$ through complex values along a closed path. $p(\vec{g}, T_\varepsilon(\vec{g}))=0$ stays true on the whole path and at the end $p$ is the same polynomial as at the start. But the zeros of $p_n$ may have changed places. By choosing the path every permutation of the zeros can be achieved, and with it every split.

A flip is defined by complex conjugation, and a polynomial can't see which zeros are conjugates of each other.

## Orthonormal densities

The densities of orthonormal pairs are only a small subset, so there smaller polynomials are possible, like the ones in [degree 3](../degree_3/degree_3_-_almost_all_solutions.md). They all have the same problem: some of their roots aren't kinetic energies, and the polynomial doesn't tell which ones.

The selection rule is the [Pauli Test](pauli_test.md). For 60 random pairs in each of the degrees 2 to 6, exactly one of **all** splits fulfills $\vec{a}_S^T\vec{a}_S=\vec{a}_{S^c}^T\vec{a}_{S^c}=0$, even with the non-real ones included. This explains why the kinetic energy came out as a rational function of $\vec{g}$ in degree 3: a solution that is unique even over $\mathbb{C}$ doesn't need roots.

For actually calculating kinetic energies the [Algorithm](algorithm.md) is the better choice.
