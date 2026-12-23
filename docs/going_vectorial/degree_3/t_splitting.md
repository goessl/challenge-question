# T Splitting

## Task

Find the set of all valid ensembles whose density also stems from a second valid ensemble with a different kinetic energy:

$$
    \mathcal{S} = \left\{\rho \mid \underbrace{\rho=\rho^T, \ \rho^2=\rho, \ \operatorname{tr}\rho=2}_\text{valid ensemble}, \ \exists\rho' \ \text{valid}: \ \underbrace{\vec{g}(\rho')=\vec{g}(\rho)}_\text{same density}, \ \underbrace{\braket{\hat{T}}_{\rho'}\neq\braket{\hat{T}}_\rho}_\text{different energy}\right\}
$$

Describe it in terms of the orbitals $\vec{v}, \vec{w}$, of $\rho$, and of the density $\vec{g}$.

## Approach

### Same density means difference in the kernel

$\vec{g}(\rho)$ is linear, so

$$
    \vec{g}(\rho)=\vec{g}(\rho') \quad\Leftrightarrow\quad \Delta:=\rho-\rho'\in\ker\vec{g}
$$

The kernel (in the symmetric matrices) is 3-dimensional, exactly the free parameters $t_2, t_3, t_4$ of [Degree 3 - Almost all Solutions](degree_3_-_almost_all_solutions.md):

$$
    K_0 = \begin{pmatrix}
        -1 & 0 & -\frac{\sqrt{2}}{2} & 0 \\
        0 & 1 & 0 & 0 \\
        -\frac{\sqrt{2}}{2} & 0 & 0 & 0 \\
        0 & 0 & 0 & 0
    \end{pmatrix}, \quad
    K_1 = \begin{pmatrix}
        0 & -\sqrt{2} & 0 & -\sqrt{3} \\
        -\sqrt{2} & 0 & 1 & 0 \\
        0 & 1 & 0 & 0 \\
        -\sqrt{3} & 0 & 0 & 0
    \end{pmatrix}, \quad
    K_2 = \begin{pmatrix}
        -1 & 0 & -\frac{\sqrt{2}}{4} & 0 \\
        0 & 0 & 0 & -\frac{\sqrt{6}}{4} \\
        -\frac{\sqrt{2}}{4} & 0 & 1 & 0 \\
        0 & -\frac{\sqrt{6}}{4} & 0 & 0
    \end{pmatrix}
$$

$$
    \frac{\partial\rho}{\partial t_2}=-2K_0, \qquad \frac{\partial\rho}{\partial t_3}=-2K_1, \qquad \frac{\partial\rho}{\partial t_4}=-\frac{2}{3}K_0+4K_2
$$

$K_0$ and $K_2$ are even (they only touch $h_0, h_2$ with each other and $h_1, h_3$ with each other), $K_1$ is odd: its off-diagonal parity block is the matrix $N$ of the [quadratic collapse](quadratic_collapse.md). $\operatorname{tr}\Delta=0$ is automatic ($g_0=\operatorname{tr}\rho$).

The energy gap is linear in $\Delta$ and nothing else:

$$
    \Delta = xK_0+yK_1+zK_2 \qquad\Rightarrow\qquad \braket{\hat{T}}_\rho-\braket{\hat{T}}_{\rho'} = \operatorname{tr}\Delta\hat{T} = x+2z
$$

So the question is: which $\Delta\in\ker\vec{g}$ are differences of two valid ensembles, and which ensembles are they?

### Difference of two projectors

Write both with their sum $R:=\rho+\rho'-I$:

$$
    \rho = \frac{1}{2}(I+R+\Delta), \qquad \rho' = \frac{1}{2}(I+R-\Delta)
$$

Then

$$
    \begin{aligned}
        \rho^2=\rho &\quad\Leftrightarrow\quad R^2+\Delta^2+(R\Delta+\Delta R)=I \\
        \rho'^2=\rho' &\quad\Leftrightarrow\quad R^2+\Delta^2-(R\Delta+\Delta R)=I \\
        \text{both} &\quad\Leftrightarrow\quad R\Delta=-\Delta R, \quad R^2=I-\Delta^2
    \end{aligned}
$$

and $\operatorname{tr}\rho=2\Leftrightarrow\operatorname{tr}R=0$.

$R$ anticommutes with $\Delta$, so it maps eigenvectors of $\Delta$ with eigenvalue $\lambda$ to ones with $-\lambda$: the spectrum of $\Delta$ is symmetric, $\{\pm a_1, \pm a_2\}$. $R^2=I-\Delta^2$ needs $a_k\leq1$. Conversely, for such a $\Delta$ with eigenvectors $\Delta\vec{d}_k^\pm=\pm a_k\vec{d}_k^\pm$

$$
    R = \sum_{k=1}^2\varepsilon_k\sqrt{1-a_k^2}\left(\vec{d}_k^+\vec{d}_k^{-T}+\vec{d}_k^-\vec{d}_k^{+T}\right), \qquad \varepsilon_k\in\{-1, +1\}
$$

does the job. $a_k=\sin\theta_k$ are the sines of the principal angles between the two occupied planes (two-projector theorem, Halmos).

A traceless $4\times4$ matrix has symmetric spectrum iff its characteristic polynomial is even, i.e. iff $\operatorname{tr}\Delta^3=0$. So

$$
    \Delta=\rho-\rho' \ \text{for valid} \ \rho, \rho' \quad\Leftrightarrow\quad \operatorname{tr}\Delta=0, \quad \operatorname{tr}\Delta^3=0, \quad \|\Delta\|\leq1
$$

($\|\cdot\|$ the largest absolute eigenvalue). Inside $\ker\vec{g}$ the first holds automatically, leaving **one cubic equation**.

### A cone over an elliptic curve

In the kernel coordinates:

$$
    \begin{aligned}
        \operatorname{tr}\Delta^3 &= -\frac{3}{4}\left(2x^3+6x^2z+3xz^2+24y^2z\right) \\
        \operatorname{tr}\Delta^2 &= 3\left(x^2+xz+4y^2+z^2\right) = 2\left(a_1^2+a_2^2\right) \\
        \det\Delta &= \frac{3}{64}\left(2xz-8y^2+3z^2\right)^2 = a_1^2a_2^2
    \end{aligned}
$$

The splitting directions form the cone

$$
    \boxed{2x^3+6x^2z+3xz^2+24y^2z=0}
$$

(in the docs' free parameters: $27\delta t_2^3-135\delta t_2^2\delta t_4+63\delta t_2\delta t_4^2-648\delta t_3^2\delta t_4+37\delta t_4^3=0$). In the chart $z=1$

$$
    y = \pm\sqrt{-\frac{x\left(2x^2+6x+3\right)}{24}}, \qquad x\in\left[\frac{-3+\sqrt{3}}{2}, 0\right] \ \text{(oval)} \quad\text{or}\quad x\leq\frac{-3-\sqrt{3}}{2} \ \text{(branch)}
$$

The branch closes through $z=0$, which is $\Delta\propto K_1$. With $\xi=-2x/z-2$, $\eta=\sqrt{96}y/z$ it is the elliptic curve

$$
    \eta^2 = \xi^3-6\xi-4 = (\xi+2)(\xi^2-2\xi-2)
$$

with three real roots, hence two real components: the oval (containing $K_2$) and the branch (containing $K_1$).

Two degenerate cases never happen on the real cone:

- $\det\Delta=0$ (the two planes share an orbital): the conic $2xz-8y^2+3z^2=0$ misses the real curve ($z=1$ would need $2x^3+6x^2+9x+9=0$, whose only real root $x\approx-1.6$ gives $y^2=(2x+3)/8<0$; $z=0$ gives $-8y^2\neq0$).
- $a_1=a_2$: numerically $a_2<0.58\,a_1$ everywhere.

So every $\Delta$ on the cone with $0<\|\Delta\|<1$ gives exactly four pairs ($\varepsilon_1, \varepsilon_2$), two at $\|\Delta\|=1$.

### At most two

**Claim:** no density carries more than two kinetic energies.

If one did, pick one ensemble per energy. So it suffices to show: there are no three valid ensembles $\rho_1, \rho_2, \rho_3$ with the same density and pairwise different energies.

#### The partner equation with a square root of one

Write a valid ensemble through its square root of one,

$$
    S := 2\rho-I, \qquad S^2=I, \qquad \operatorname{tr}S=0
$$

($\rho^2=\rho\Leftrightarrow\left(\rho-\frac{1}{2}\right)^2=\frac{1}{4}$). $\rho'=\rho-\Delta$ is valid iff (see [the partner equation](#the-partner-equation) below)

$$
    \begin{aligned}
        0 &= \Delta^2+\Delta-\rho\Delta-\Delta\rho &&\mid \rho=\frac{1}{2}(I+S) \\
        0 &= \Delta^2+\Delta-\frac{1}{2}(S\Delta+\Delta S)-\Delta &&\mid \cdot(-2) \\
        S\Delta+\Delta S &= 2\Delta^2
    \end{aligned}
$$

So the partners of $\rho$ are the solutions $\Delta=xK_0+yK_1+zK_2$ of ten quadratic equations in three unknowns, always including $\Delta=0$. Write $\{A, B\}:=AB+BA$ and $\left\langle A, B\right\rangle:=\operatorname{tr}AB$.

#### First stage: four linear equations

The six products $\{K_a, K_b\}$, $a\leq b$, are linearly independent, so a 4-dimensional space $\mathcal{N}$ of symmetric matrices is orthogonal to all of them:

$$
    N_1 = \begin{pmatrix}
        0 & \frac{\sqrt{2}}{3} & 0 & -\frac{5\sqrt{3}}{9} \\
        \frac{\sqrt{2}}{3} & 0 & 1 & 0 \\
        0 & 1 & 0 & 0 \\
        -\frac{5\sqrt{3}}{9} & 0 & 0 & 0
    \end{pmatrix}, \quad
    N_2 = \begin{pmatrix}
        1 & 0 & 2\sqrt{2} & 0 \\
        0 & -6 & 0 & \frac{5\sqrt{6}}{3} \\
        2\sqrt{2} & 0 & 1 & 0 \\
        0 & \frac{5\sqrt{6}}{3} & 0 & 0
    \end{pmatrix}, \quad
    N_3 = \begin{pmatrix}
        0 & \frac{\sqrt{3}}{3} & 0 & -\frac{\sqrt{2}}{3} \\
        \frac{\sqrt{3}}{3} & 0 & 0 & 0 \\
        0 & 0 & 0 & 1 \\
        -\frac{\sqrt{2}}{3} & 0 & 1 & 0
    \end{pmatrix}, \quad
    N_4 = \begin{pmatrix}
        0 & 0 & \frac{\sqrt{2}}{2} & 0 \\
        0 & -1 & 0 & \frac{\sqrt{6}}{6} \\
        \frac{\sqrt{2}}{2} & 0 & 0 & 0 \\
        0 & \frac{\sqrt{6}}{6} & 0 & 1
    \end{pmatrix}
$$

$\Delta^2=\frac{1}{2}\sum_{a,b}\delta_a\delta_b\{K_a, K_b\}$, so pairing the partner equation with $N_i$ kills its right hand side:

$$
    C(\vec{g})\vec{\delta}=\vec{0}, \qquad C_{ik}=\left\langle N_i, \{S, K_k\}\right\rangle, \qquad \vec{\delta}=(x, y, z)^T
$$

$C$ depends on the density only: $\left\langle N_i, \{S, K_k\}\right\rangle=\left\langle S, \{N_i, K_k\}\right\rangle$ and $\{N_i, K_k\}\perp\ker\vec{g}$, because $\left\langle\{N_i, K_k\}, K_l\right\rangle=\left\langle N_i, \{K_k, K_l\}\right\rangle=0$. So every ensemble with density $\vec{g}$ gives the same $C(\vec{g})$, and all differences inside one density lie in $\ker C(\vec{g})$. These are four linear equations of the same kind as the [Cramer approach](degree_3_-_almost_all_solutions.md#selection), written without a basis.

Additionally, for any two valid ensembles

$$
    \operatorname{tr}\Delta^2 = 4-2\operatorname{tr}\rho\rho' = 2\operatorname{tr}\rho\Delta
$$

is a sphere through $\Delta=0$ in the kernel.

#### The shape of $C$

With the six linear forms

$$
    x_1=C_{31}, \quad x_2=C_{33}, \quad x_3=C_{22}, \qquad y_1=C_{41}, \quad y_2=C_{21}, \quad y_3=C_{23}
$$

the whole matrix is

$$
    C = \begin{pmatrix}
        \sqrt{6}\left(-\frac{8}{3}x_1+x_2\right) & \frac{4}{3}y_1 & \sqrt{6}\left(-\frac{3}{2}x_1+\frac{1}{3}x_2\right) \\
        y_2 & x_3 & y_3 \\
        x_1 & \frac{2\sqrt{6}}{3}y_1 & x_2 \\
        y_1 & \sqrt{6}\left(6x_1-2x_2\right) & 0
    \end{pmatrix}
$$

The $x_k$ only see the odd coefficients $g_1, g_3, g_5$, the $y_k$ only the even ones $g_2, g_4, g_6$, and the six forms are independent (a coordinate system for $S$ modulo $\ker\vec{g}$). $x_1=x_2=0$ is $(g_1, g_3, g_5)\parallel(4\sqrt{30}, 12\sqrt{5}, 15)$, and $y_1=0$ is $\tilde{\Gamma}=0$ of the [quadratic collapse](quadratic_collapse.md#in-terms-of-the-density).

#### Cases by rank

- $\operatorname{rank}C=3$: only $\Delta=0$, **one ensemble**.
- $\operatorname{rank}C=2$: the differences lie on a line through $0$, which meets the sphere only once more: **at most two ensembles**.
- $\operatorname{rank}C\leq1$ $\Leftrightarrow$ $x_1=x_2=y_1=0$. The minors of rows 1 and 3 give $y_1(-12x_1+4x_2)=6x_1y_1=0$. If $y_1\neq0$, then $x_1=x_2=0$, and rows 1 and 4 are $(0, \frac{4}{3}y_1, 0)$ and $(y_1, 0, 0)$, rank 2. So $y_1=0$. Then rows 3 and 4 give $x_1(6x_1-2x_2)=x_2(6x_1-2x_2)=0$. So either $x_1=x_2=0$, or $x_2=3x_1$, and then the minor $\frac{3}{2}x_1^2-3x_1x_2+x_2^2=\frac{3}{2}x_1^2$ of rows 1 and 3 forces $x_1=0$ as well. What is left is the single row $(y_2, x_3, y_3)$.
- $\operatorname{rank}C=0$: all six forms vanish, so $S\in\ker\vec{g}$. But no $S\in\ker\vec{g}$ has $S^2=I$: the Gröbner basis of the ten equations $(xK_0+yK_1+zK_2)^2=I$ is $\{1\}$ (no solution, not even complex). **Never happens.**

#### Rank 1: three ensembles are stuck in a plane

Let $\operatorname{rank}C=1$ and $L:=\ker C(\vec{g})$, a plane. Suppose $\rho_1, \rho_2, \rho_3$ have this density and pairwise different energies. Their three differences are pairwise non-parallel (a triangle) and lie in $L$. Each is a difference of two valid ensembles, so it lies on the cone, i.e. its direction is a point of the elliptic curve. In the projective plane $L$ is a line, and a smooth cubic contains no line, so it meets $L$ in at most three points. **The three sides of the triangle point exactly along the three intersection points of the curve with $L$.**

*(a) $K_1\in L$* ($x_3=0$). $K_1$ is on the curve ($x=z=0$), so it is one of the three intersection points, and one side of the triangle is parallel to $K_1$. Along $K_1$ the energy gap is $x+2z=0$, so two of the three energies agree. Contradiction.

*(b) $K_1\notin L$*. Then $L=\operatorname{span}(e_1, e_2)$ with $e_1=K_0+pK_1$, $e_2=K_2+qK_1$, $p, q\in\mathbb{R}$. Take $S$ of $\rho_1$; its partners $\Delta_2=\rho_1-\rho_2$ and $\Delta_3=\rho_1-\rho_3$ span $L$. Insert $\Delta=se_1+te_2$:

$$
    s\{S, e_1\}+t\{S, e_2\} = 2\left(s^2e_1^2+st\{e_1, e_2\}+t^2e_2^2\right)
$$

Pair with any $Y\perp Q(L):=\operatorname{span}(e_1^2, \{e_1, e_2\}, e_2^2)$: the right hand side drops out, $s\left\langle Y, \{S, e_1\}\right\rangle+t\left\langle Y, \{S, e_2\}\right\rangle=0$. This holds for the two independent $(s, t)$ of $\Delta_2$ and $\Delta_3$, so both coefficients vanish, for every such $Y$:

$$
    \{S, e_1\}\in Q(L), \qquad \{S, e_2\}\in Q(L)
$$

That is linear in $S$, and every $S\in L$ solves it trivially. Any other solution has, modulo $\ker\vec{g}$, $x_1=x_2=y_1=0$ and $(y_2, x_3, y_3)\propto(-p, 1, -q)$ (pairing with $\mathcal{N}\subset Q(L)^\perp$ gives $L\subseteq\ker C(S)$). So, up to $L$, $S=\lambda\sigma_0+\mu K_1$ with the one fixed matrix

$$
    \sigma_0 = \begin{pmatrix}
        \frac{19p}{18}-\frac{4q}{9} & -\frac{7\sqrt{2}}{48} & \frac{\sqrt{2}(-7p+3q)}{12} & \frac{\sqrt{3}}{24} \\
        -\frac{7\sqrt{2}}{48} & -\frac{p}{9}+\frac{q}{18} & -\frac{1}{6} & \frac{\sqrt{6}(-5p+q)}{36} \\
        \frac{\sqrt{2}(-7p+3q)}{12} & -\frac{1}{6} & \frac{p}{18}-\frac{q}{9} & -\frac{\sqrt{6}}{16} \\
        \frac{\sqrt{3}}{24} & \frac{\sqrt{6}(-5p+q)}{36} & -\frac{\sqrt{6}}{16} & -p+\frac{q}{2}
    \end{pmatrix}
$$

($\sigma_0\perp\ker\vec{g}$, traceless, $x_3=1$, $y_2=-p$, $y_3=-q$). $\mu$ alone does not work ($\{K_1, e_j\}\notin Q(L)$ by independence of the products), so $\lambda=1$. Write $\{\sigma_0, e_j\}=\sum_{c,d}T^{(j)}_{cd}K_cK_d$ and $\vec{n}=(-p, 1, -q)^T$. Then $\{S, e_j\}\in Q(L)$ becomes $T^{(j)}\vec{n}=-\mu\vec{e}_j$ for $j=1, 2$, i.e. five polynomial equations in $p, q$:

$$
    \begin{aligned}
        24pq-16q^2-1 &= 0 \\
        36p^3-24p^2q+3p-q &= 0 \\
        96p^2q-144pq^2-3p+80q^3+6q &= 0 \\
        12p^2-48pq+40q^2+3 &= 0
    \end{aligned}
$$

(the first one appears twice). Their Gröbner basis is

$$
    p = -\frac{80q^3+8q}{3}, \qquad q^4+\frac{q^2}{8}+\frac{1}{640}=0 \quad\Leftrightarrow\quad q^2=\frac{-5\pm\sqrt{15}}{80}<0
$$

No real $q$. So for every real plane $L\not\ni K_1$ the solutions are exactly $S\in L\subset\ker\vec{g}$, and those have no $S^2=I$ (rank 0 case). Contradiction.

#### Conclusion

**No density carries three different kinetic energies.** Two are attained (the [splitting example](#parity-symmetric-pairs)). Three *ensembles* with one density do exist, as case (a) allows. At two isolated densities $\vec{z}^*$ and $\vec{z}^{**}=\vec{g}(I)-\vec{z}^*$, the parity symmetric

$$
    \rho^*=\vec{e}\vec{e}^T+\vec{o}\vec{o}^T, \qquad \vec{e}=\cos\vartheta\,h_0+\sin\vartheta\,h_2, \quad \vec{o}=\cos\varphi\,h_1+\sin\varphi\,h_3, \qquad \vartheta\approx-0.953326, \ \varphi\approx0.258453
$$

has two partners $\Delta=(x, \pm y, z)\approx(0.869353, \pm0.139141, -0.314427)$, mirror images under parity, differing by a multiple of $K_1$. The energies are $1.76128$ and $1.52078$ twice. ($\vec{z}^{**}$ is the particle-hole image $I-\rho$, with $T\to4-T$.)

All exact steps were checked with sympy (the matrix $C$, the Gröbner bases), and the rank-1 elimination was cross-checked numerically: for random real $p, q$ the linear system has exactly the 2-dimensional solution space $L$, and a third solution appears only at the four imaginary roots.

## Solution

$$
    \boxed{\mathcal{S} = \left\{\rho=\frac{1}{2}\left(I+R+\Delta\right) \ \middle| \ \begin{array}{l}
        \Delta=xK_0+yK_1+zK_2\neq0, \ 2x^3+6x^2z+3xz^2+24y^2z=0, \ \|\Delta\|\leq1, \ x+2z\neq0 \\
        R=\sum_k\varepsilon_k\sqrt{1-a_k^2}\left(\vec{d}_k^+\vec{d}_k^{-T}+\vec{d}_k^-\vec{d}_k^{+T}\right), \ \varepsilon_k=\pm1
    \end{array}\right\}}
$$

The partner is $\rho'=\frac{1}{2}(I+R-\Delta)$, with $\braket{\hat{T}}_\rho-\braket{\hat{T}}_{\rho'}=x+2z$.

In orbitals: with $\cos2\varphi_k=a_k$, i.e. $\varphi_k=\pm\frac{1}{2}\arccos a_k$ (the sign is $\varepsilon_k$),

$$
    \begin{aligned}
        \vec{v} &= \cos\varphi_1\vec{d}_1^++\sin\varphi_1\vec{d}_1^- & \vec{v}' &= \sin\varphi_1\vec{d}_1^++\cos\varphi_1\vec{d}_1^- \\
        \vec{w} &= \cos\varphi_2\vec{d}_2^++\sin\varphi_2\vec{d}_2^- & \vec{w}' &= \sin\varphi_2\vec{d}_2^++\cos\varphi_2\vec{d}_2^-
    \end{aligned}
$$

The partner orbitals are the mirror images in the bisectors of $\vec{d}_k^+$ and $\vec{d}_k^-$, and $|\braket{\vec{v}|\vec{v}'}|=\sqrt{1-a_1^2}=\cos\theta_1$.

Parameters: a direction on the curve (1), a scale $\|\Delta\|\in]0, 1]$ (1), and the discrete $\varepsilon_1, \varepsilon_2$. So $\mathcal{S}$ is 2-dimensional, codimension 2 in $\mathrm{Gr}(2, 4)$. Every $\rho\in\mathcal{S}$ has exactly one partner, except $\rho^*$ and its particle-hole image $I-\rho^*$. Each of those two has two partners (with the same energy, see [at most two](#conclusion)), so there, and only there, the parametrisation is two-to-one. Swapping $\rho\leftrightarrow\rho'$ is $\Delta\to-\Delta$. On the unit sphere the oval lifts to two circles ($\hat{\Delta}$ and $-\hat{\Delta}$ on different ones), the branch to one.

!!! note "Non-unique $\rho$, unique $T$"
    
    On the cone, $x+2z=0$ gives $2z(12y^2+z^2)=0$, so only $\Delta\propto K_1$. These pairs are different ensembles with the same energy. Both have their odd block $X\propto N$, hence an even density ($g_1=g_3=g_5=0$), and both lie in the collapse piece $\mathcal{C}_3$.

## In terms of the density

$\vec{g}(\rho)=\vec{g}(\rho')=\vec{g}\left(\frac{1}{2}(I+R)\right)$: the midpoint has the same density. Its eigenvalues pair up, $\lambda\leftrightarrow1-\lambda$.

From $\vec{g}$ alone the rank of the Cramer matrix $C(\vec{g})$ tells where one is:

| $\operatorname{rank}C(\vec{g})$ | where | ensembles with this $\vec{g}$ |
|---|---|---|
| 3 | generic | 1 |
| 2 | $\vec{g}(\mathcal{S})$, codimension 2 | exactly 2, different $T$ |
| 1 | $x_1=x_2=y_1=0$, contains $\vec{g}(\mathcal{C}_3)$ of the [quadratic collapse](quadratic_collapse.md) | 1, except on curves; 3 (two energies) at $\vec{z}^*, \vec{z}^{**}$ |
| 0 | never | |

- $\operatorname{rank}C\leq2$ is where all four 3-out-of-4 picks give $0/0$ (all four $3\times3$ minors vanish). That set is $\vec{g}(\mathcal{S})\cup\vec{g}(\mathcal{C}_3)$, not only splitting.
- Numerically: every one of 219 rank 2 points had a real partner; all 80 rank $\leq1$ points lay in $\mathcal{C}_3$ ($(g_1, g_3, g_5)\parallel(4\sqrt{30}, 12\sqrt{5}, 15)$ and $\tilde{\Gamma}=0$) and had no partner, not even a complex one.
- The exceptional curves inside $\operatorname{rank}C\leq1$: the $K_1$ pairs (equal $T$) and splitting pairs inside $\mathcal{C}_3$.

On $\mathcal{S}$ both energies are the roots of the quadratic, $d_2T^2+d_1T+d_0=d_2(T-T_\rho)(T-T_{\rho'})$ (Vieta), unless $d_2=0$.

## Properties

### Size of the gap

$|x+2z|$ at $\|\Delta\|=1$: largest on the oval, $\frac{4\sqrt{2}}{3}\approx1.886$ at $\Delta\propto K_2$; on the branch at most $\approx0.397$, and $0$ at $K_1$. The gap shrinks linearly with $\|\Delta\|$.

### Parity symmetric pairs

$\Delta\propto K_2$ keeps both ensembles parity symmetric (one even and one odd orbital), for all $\varepsilon$. This family contains the largest gap. One of its two pairs at $\|\Delta\|=1$, $\Delta=\frac{2\sqrt{2}}{3}K_2$, is the [splitting example](rho3_splitting_example.ipynb):

$$
    \braket{\hat{T}} = 2+\frac{4\sqrt{2}-\sqrt{6}}{6}\approx2.5346 \quad\text{vs}\quad 2-\frac{4\sqrt{2}+\sqrt{6}}{6}\approx0.6489
$$

(the other one has $3.3511$ vs $1.4654$).

The other two even directions ($y=0$, $x/z=\frac{-3\pm\sqrt{3}}{2}$) do not give parity symmetric ensembles.

### Boundaries

- $\|\Delta\|\to0$: $\rho$ and $\rho'$ merge, the gap closes. This is the fold of the density map.
- $\|\Delta\|=1$: one pair of orbitals is orthogonal ($\theta_1=\frac{\pi}{2}$), $\varepsilon_1$ no longer matters.
- Never: a shared orbital ($\det\Delta>0$) or equal principal angles.

### Overlap with the quadratic collapse

$\mathcal{S}\cap\mathcal{C}=\mathcal{S}\cap\{d_2=0\}$, 1-dimensional (see [quadratic collapse](quadratic_collapse.md#overlap-with-splitting)): the whole $K_2$ family (inside $\mathcal{C}_1$) and curves inside $\mathcal{C}_3$; none found in $\mathcal{C}_2$.

## Sampling

The solution is a direct sampler: pick a branch and $x$ (and the sign of $y$) on the curve, a scale $\|\Delta\|$, and $\varepsilon_1, \varepsilon_2$; exclude $\Delta\propto K_1$ (measure zero). [`split_sampler.py`](split_sampler.py) does this with a different curve parametrisation.

!!! danger "Measure"
    
    Same open question as for the collapse: uniform in the parameters, the surface measure induced by Haar on $\mathrm{Gr}(2, 4)$, or Haar conditioned on proximity. `sample_split` is uniform in neither the curve's arc length nor the induced measure.

## Sampling

Two samplers, [`split_sampler.py`](split_sampler.py): one that only produces splitting ensembles, one that only produces ensembles that provably do **not** split. Together they test the implicit polynomials of [rho3_implicit_fit.ipynb](rho3_implicit_fit.ipynb) separately: the first must give two kinetic energies, the second exactly one.

### On $\mathcal{S}$

The solution above is already a parametrisation, so there is nothing to solve and nothing to reject:

1. draw $y, z$, solve the cubic $2x^3+6x^2z+3xz^2+24y^2z=0$ for $x$ (a cubic in one unknown, pick a real root),
2. $\Delta = xK_0+yK_1+zK_2$, rescaled to $\|\Delta\|=$ a random value in $]0, 1]$,
3. diagonalise $\Delta$, pair the eigenvectors $\vec{d}_k^\pm$ of $\pm a_k$ and build $R$ with random signs $\varepsilon_k$,
4. $\rho=\frac{1}{2}(I+R+\Delta)$, $\rho'=\frac{1}{2}(I+R-\Delta)$.

Both energies come for free, $\braket{\hat{T}}_\rho$ and $\braket{\hat{T}}_{\rho'}=\braket{\hat{T}}_\rho-\operatorname{tr}\Delta\hat{T}$.

### Away from $\mathcal{S}$

Here the task is the opposite: draw $\rho$ from the usual uniform ensembles, but keep only those that are at least some distance $\delta$ away from *every* splitting ensemble. Since $\mathcal{S}$ is 2-dimensional, "not exactly on it" is automatic and worthless — a sample could still sit $10^{-6}$ next to it, where the two energies are indistinguishable.

#### The partner equation

$\rho'=\rho-\Delta$ is a valid ensemble iff

$$
    \begin{aligned}
        \rho-\Delta &= (\rho-\Delta)^2 &&\mid \text{expand} \
        \rho-\Delta &= \rho^2-\rho\Delta-\Delta\rho+\Delta^2 &&\mid \rho^2=\rho \
        0 &= \Delta^2+\Delta-\rho\Delta-\Delta\rho =: F_\rho(\Delta)
    \end{aligned}
$$

($\operatorname{tr}\rho'=2$ is automatic for $\Delta\in\ker\vec{g}$). So

$$
    \rho\in\mathcal{S} \quad\Leftrightarrow\quad F_\rho(\Delta)=0 \ \text{for some} \ \Delta\in\ker\vec{g}, \ \Delta\neq0
$$

#### The residual is a distance

$F_\rho(\Delta)$ is not just a yes/no test — how badly it fails bounds how far away $\mathcal{S}$ is. Let $\sigma\in\mathcal{S}$ be *any* splitting ensemble, with partner difference $\Delta_\sigma$, and let $E=\sigma-\rho$. Only the two middle terms of $F$ depend on the ensemble, and they are linear in it:

$$
    F_\rho(\Delta)-F_\sigma(\Delta) = (\sigma-\rho)\Delta+\Delta(\sigma-\rho) = E\Delta+\Delta E
$$

Insert $\Delta=\Delta_\sigma$, where $F_\sigma(\Delta_\sigma)=0$:

$$
    \begin{aligned}
        \|F_\rho(\Delta_\sigma)\|_F &= \|E\Delta_\sigma+\Delta_\sigma E\|_F &&\mid \|AB\|_F\leq\|A\|\|B\|_F \
        \|F_\rho(\Delta_\sigma)\|_F &\leq 2\|E\|\|\Delta_\sigma\|_F &&\mid \div \ 2\|\Delta_\sigma\|_F \
        \|\sigma-\rho\| &\geq \frac{\|F_\rho(\Delta_\sigma)\|_F}{2\|\Delta_\sigma\|_F} \geq \min_{\Delta\neq0}\frac{\|F_\rho(\Delta)\|_F}{2\|\Delta\|_F} =: m(\rho)
    \end{aligned}
$$

$\sigma$ was arbitrary, so **no splitting ensemble is closer to $\rho$ than $m(\rho)$** — and $m$ needs no knowledge of $\mathcal{S}$, only of $\rho$. Keeping the draws with $m(\rho)\geq\delta$ gives the sampler.

#### Computing $m$

Split $\Delta=s\hat{\Delta}$ into a scale $s$ and a direction $\|\hat{\Delta}\|_F=1$. $F$ is quadratic with no constant term, so one factor of $s$ cancels:

$$
    \frac{\|F_\rho(s\hat{\Delta})\|_F}{2\|s\hat{\Delta}\|_F}
    = \frac{\|s^2A+sL\|_F}{2|s|} = \frac{\|sA+L\|_F}{2}, \qquad
    A := \hat{\Delta}^2, \quad L := \hat{\Delta}-\rho\hat{\Delta}-\hat{\Delta}\rho
$$

Minimising over the scale alone is the closest point of a line to the origin, exactly as in [Some Algebra](some_algebra.md): the minimum is the part of $L$ perpendicular to $A$,

$$
    \min_s\|sA+L\|_F = \left\|L-\frac{\left\langle A, L\right\rangle}{\left\langle A, A\right\rangle}A\right\|_F
    \qquad\text{at}\qquad s=-\frac{\left\langle A, L\right\rangle}{\left\langle A, A\right\rangle}
$$

What is left is a minimisation over the *direction* only — three kernel coordinates up to scale — which is a small compact search done numerically (multistart plus Gauss-Newton).

!!! note "Why the bound is not the exact distance"

    $m$ is a lower bound, measured at roughly $0.3$ of the true distance, because $\|AB\|_F\leq\|A\|\|B\|_F$ is only an equality in special positions. That is the safe direction: $\delta$ never promises more than it delivers. $m=0$ exactly on $\mathcal{S}$, where $\hat{\Delta}$ is the true partner direction and $L=-sA$.

!!! danger "Complex partners and the collapse set"

    Two caveats:
    
    - $\hat{\Delta}$ is minimised over *complex* directions. Some densities have a partner that is a complex solution of $F_\rho(\Delta)=0$; the four Cramer picks collapse there too, so those ensembles are excluded as well. Excluding more is safe.
    - $m$ does **not** see the quadratic collapse set $\mathcal{C}$ of [Quadratic Collapse](quadratic_collapse.md), which has no partner at all: on the parity slice $X=0$ the bound has median $0.10$, i.e. those ensembles pass as "far from splitting". They are: $T$ is unique there. Only the quadratic dies, and $g_1=g_3=g_5=0$ detects that exactly, without a distance.

