# Quadratic Collapse

## Task

The implicit quadratic from [Degree 3 - Almost all Solutions](degree_3_-_almost_all_solutions.md)

$$
    d_2(\vec{g})T^2+d_1(\vec{g})T+d_0(\vec{g})=0, \qquad d_2(\vec{g})=\frac{36g_1}{275}-\frac{48\sqrt{30}g_5}{1375}
$$

says nothing where it degenerates to $0=0$. That happens exactly where $d_2=d_1=0$: the physical $T$ is always a root, so $d_0=-d_2T^2-d_1T=0$ follows.

Find the set of all valid ensembles where this happens:

$$
    \mathcal{C} = \left\{\rho \mid \underbrace{\rho=\rho^T, \ \rho^2=\rho, \ \operatorname{tr}\rho=2}_\text{valid ensembles}, \ \underbrace{d_2(\vec{g}(\rho))=d_1(\vec{g}(\rho))=0}_\text{the quadratic collapses}\right\}
$$

Describe it in terms of the orbitals $\vec{v}, \vec{w}$, of $\rho$, and of the density $\vec{g}$.

## Approach

### Parity

Hermite functions have parity, $h_j(-x)=(-1)^jh_j(x)$. Reorder the basis so that the even functions $h_0, h_2$ come first and the odd ones $h_1, h_3$ second, and write $\rho$ in blocks:

$$
    \rho = \begin{pmatrix}
        E & X \\
        X^T & O
    \end{pmatrix}, \qquad
    E = \begin{pmatrix}
        \rho_{00} & \rho_{02} \\
        \rho_{02} & \rho_{22}
    \end{pmatrix}, \quad
    O = \begin{pmatrix}
        \rho_{11} & \rho_{13} \\
        \rho_{13} & \rho_{33}
    \end{pmatrix}, \quad
    X = \begin{pmatrix}
        \rho_{01} & \rho_{03} \\
        \rho_{21} & \rho_{23}
    \end{pmatrix}
$$

The even coefficients $g_0, g_2, g_4, g_6$ only contain entries of $E$ and $O$. The odd ones only contain entries of $X$:

$$
    \begin{aligned}
        g_1 &= 2\rho_{01}+2\sqrt{2}\rho_{21}+2\sqrt{3}\rho_{23} \\
        g_3 &= 2\rho_{03}+2\sqrt{3}\rho_{21}+6\sqrt{2}\rho_{23} \\
        g_5 &= 2\sqrt{10}\rho_{23}
    \end{aligned}
$$

Every monomial of $d_2$ and $d_1$ contains exactly one odd $g_j$ (every monomial of $d_0$ an odd number of them). So $d_2$ and $d_1$ are **linear in $X$**. With the Frobenius product $\left\langle P, Q\right\rangle=\operatorname{tr}P^TQ=\sum_{ij}P_{ij}Q_{ij}$:

$$
    \begin{aligned}
        d_2 &= \frac{72}{275}\left\langle M, X\right\rangle, &
        M &= \begin{pmatrix}
            1 & 0 \\
            \sqrt{2} & -\frac{5\sqrt{3}}{3}
        \end{pmatrix} \\
        d_1 &= \left\langle M_1, X\right\rangle, &
        M_1 &= \frac{1}{275}\begin{pmatrix}
            96\sqrt{2}\rho_{02}+96\rho_{11}+128\sqrt{6}\rho_{13}+240\rho_{22}-48\rho_{33}-432 & -152\sqrt{3}\rho_{02}-76\sqrt{6}\rho_{11}-360\rho_{13}-128\sqrt{6}\rho_{22}-20\sqrt{6}\rho_{33}+112\sqrt{6} \\
            -264\rho_{02}-132\sqrt{2}\rho_{11}-104\sqrt{3}\rho_{13}-144\sqrt{2}\rho_{22}-108\sqrt{2}\rho_{33}-96\sqrt{2} & 72\sqrt{6}\rho_{02}+72\sqrt{3}\rho_{11}-360\sqrt{2}\rho_{13}-144\sqrt{3}\rho_{22}+40\sqrt{3}\rho_{33}+496\sqrt{3}
        \end{pmatrix}
    \end{aligned}
$$

where $M_1$ depends only on $E$ and $O$. The first piece of the answer follows immediately: $X=0$ implies collapse.

### Parity adapted orbitals

The same trick as the circle equation in the [whole solution set](../../any_wavefunctions/whole_solution_set.md): split every orbital between the parities with an angle.

Any orthonormal pair $\vec{v}, \vec{w}$ with $\rho=\vec{v}\vec{v}^T+\vec{w}\vec{w}^T$ can be rotated within its plane without changing $\rho$. Split into even and odd parts, $\vec{v}=\vec{v}_E+\vec{v}_O$, $\vec{w}=\vec{w}_E+\vec{w}_O$, and use the rotation to make the even parts orthogonal, $\vec{v}_E\perp\vec{w}_E$ (diagonalise their $2\times2$ Gram matrix). Then

$$
    \begin{aligned}
        0 &= \braket{\vec{v}|\vec{w}} = \underbrace{\braket{\vec{v}_E|\vec{w}_E}}_{=0}+\braket{\vec{v}_O|\vec{w}_O} &&\mid \text{parities are orthogonal} \\
        \Rightarrow\quad \vec{v}_O &\perp \vec{w}_O
    \end{aligned}
$$

and normalisation $\|\vec{v}_E\|^2+\|\vec{v}_O\|^2=1$ is a circle equation again. So every valid ensemble can be written as

$$
    \begin{aligned}
        \vec{v} &= \cos\theta_1\vec{e}_1+\sin\theta_1\vec{o}_1 \\
        \vec{w} &= \cos\theta_2\vec{e}_2+\sin\theta_2\vec{o}_2
    \end{aligned} \qquad
    \begin{aligned}
        \vec{e}_1 &= \cos\alpha\,h_0+\sin\alpha\,h_2, & \vec{e}_2 &= -\sin\alpha\,h_0+\cos\alpha\,h_2 \\
        \vec{o}_1 &= \cos\beta\,h_1+\sin\beta\,h_3, & \vec{o}_2 &= -\sin\beta\,h_1+\cos\beta\,h_3
    \end{aligned}
$$

with four angles $\alpha, \beta, \theta_1, \theta_2$, which is exactly $\dim\mathrm{Gr}(2, 4)=4$. (A reflected frame $\vec{e}_2\to-\vec{e}_2$ is absorbed by $\theta_2\to-\theta_2$ and $\vec{w}\to-\vec{w}$.) With $u_k=\cos2\theta_k$, $s_k=\sin2\theta_k$ the blocks become

$$
    \begin{aligned}
        E &= \frac{1+u_1}{2}\vec{e}_1\vec{e}_1^T+\frac{1+u_2}{2}\vec{e}_2\vec{e}_2^T \\
        O &= \frac{1-u_1}{2}\vec{o}_1\vec{o}_1^T+\frac{1-u_2}{2}\vec{o}_2\vec{o}_2^T \\
        X &= \frac{s_1}{2}\vec{e}_1\vec{o}_1^T+\frac{s_2}{2}\vec{e}_2\vec{o}_2^T
    \end{aligned}
$$

Up to signs this is the singular value decomposition of $X$, and

$$
    \operatorname{tr}E = 1+\frac{u_1+u_2}{2}
$$

is the expected number of particles in even orbitals.

### Two linear forms

Plugged in, both coefficients are linear forms in $\vec{s}=(s_1, s_2)^T$:

$$
    \begin{aligned}
        d_2 &= a_1s_1+a_2s_2, & a_k &= \frac{36}{275}\vec{e}_k^TM\vec{o}_k \\
        d_1 &= b_1s_1+b_2s_2, & b_k &= \frac{1}{2}\vec{e}_k^TM_1\vec{o}_k
    \end{aligned}
$$

($a_k$ depends on $\alpha, \beta$; $b_k$ also on $u_1, u_2$ through $M_1$). So

$$
    d_2=d_1=0 \quad\Leftrightarrow\quad \begin{pmatrix}
        a_1 & a_2 \\
        b_1 & b_2
    \end{pmatrix}\vec{s}=\vec{0} \quad\Leftrightarrow\quad \vec{s}=\vec{0} \quad\lor\quad \left(a_1s_1+a_2s_2=0 \ \land \ a_1b_2-a_2b_1=0\right)
$$

$\vec{s}=\vec{0}$ is $X=0$ again.

### The determinant factorises

Symbolically (verified with sympy):

$$
    a_1b_2-a_2b_1 = -\frac{\sqrt{3}}{2}\,\Gamma\,\tilde{\beta}, \qquad
    \begin{aligned}
        \Gamma &= \frac{\sqrt{2}}{2}\sin2\alpha-\cos2\beta+\frac{\sqrt{6}}{6}\sin2\beta \\
        \tilde{\beta} &= \left(\frac{24}{275}\right)^2(u_1+u_2)+\frac{a_1^2-a_2^2}{2}(u_1-u_2)
    \end{aligned}
$$

Both factors have a meaning.

$\Gamma$ is a determinant itself. A second fixed matrix

$$
    L = \begin{pmatrix}
        0 & 1 \\
        \sqrt{3} & -\sqrt{2}
    \end{pmatrix}, \qquad l_k=\vec{e}_k^TL\vec{o}_k, \qquad \left\langle L, X\right\rangle=\frac{l_1s_1+l_2s_2}{2}
$$

gives

$$
    \Gamma = \frac{275}{36\sqrt{2}}\left(a_1l_2-a_2l_1\right)
$$

so $\Gamma=0$ exactly when the linear forms $\vec{a}\cdot\vec{s}$ and $\vec{l}\cdot\vec{s}$ are parallel.

$\tilde{\beta}$ is linear in $\rho$: with $u_1+u_2=2(\operatorname{tr}E-1)$ and $\left\langle M, EM-MO\right\rangle$ collecting the $a_k^2(u_1-u_2)$ part,

$$
    \tilde{\beta} = \frac{144}{275^2}\beta, \qquad \beta = 9\left\langle M, EM-MO\right\rangle-94\left(\operatorname{tr}E-1\right)
$$

On $d_2=0$ the vector $\vec{s}$ is proportional to $(a_2, -a_1)^T$, and putting everything together:

$$
    \boxed{d_1 = -\frac{2\sqrt{6}}{275}\left\langle L, X\right\rangle\beta \qquad \text{for every valid ensemble with } d_2=0}
$$

(This holds only on valid ensembles, it is not a polynomial identity.) So the collapse is

$$
    d_2 = 0 \quad\land\quad \left(\left\langle L, X\right\rangle=0 \ \lor \ \beta=0\right)
$$

### The $\beta$ branch

For valid ensembles, $\beta=0$ together with $d_2=0$ is the same as $\operatorname{tr}E=1$. Assume $\vec{s}\neq\vec{0}$ (otherwise $X=0$), and abbreviate $c=(24/275)^2>0$, $d=(a_1^2-a_2^2)/2$:

$$
    \begin{aligned}
        \tilde{\beta}=0 &: \quad (c+d)u_1+(c-d)u_2=0 \\
        d_2=0 &: \quad a_1s_1=-a_2s_2 \quad\Rightarrow\quad a_1^2(1-u_1^2)=a_2^2(1-u_2^2)
    \end{aligned}
$$

- $d=0$: then $c(u_1+u_2)=0$, so $u_1+u_2=0$, i.e. $\operatorname{tr}E=1$.
- $d=\pm c$: then $u_1=0$ (resp. $u_2=0$), and the second equation gives $a_1^2\leq a_2^2$ (resp. $\geq$), i.e. $d\leq0$ (resp. $\geq0$). Contradiction.
- otherwise: eliminating $u_2$ gives
    
    $$
        (c-d)^2 = u_1^2\left((c-d)^2-2ca_2^2\right) \leq (c-d)^2
    $$
    
    Equality needs $u_1^2=1$ and $a_2=0$. By symmetry also $u_2^2=1$ and $a_1=0$, so $\vec{s}=\vec{0}$. Contradiction.

Conversely, $\operatorname{tr}E=1$ means $u_2=-u_1$, $s_2=\pm s_1$, so $d_2=s_1(a_1\pm a_2)=0$ forces $a_1^2=a_2^2$ and $\tilde{\beta}=0$.

## Solution

$$
    \boxed{\mathcal{C} = \left\{\rho=\begin{pmatrix}E&X\\X^T&O\end{pmatrix} \ \text{valid} \ \middle| \ \left\langle M, X\right\rangle=0 \ \land \ \left(\left\langle L, X\right\rangle=0 \ \lor \ \operatorname{tr}E=1\right)\right\}}
$$

All three conditions are linear in $\rho$, so the collapse set is the union of two linear sections of the manifold of valid ensembles. It consists of three 2-dimensional pieces (codimension 2 in the 4-dimensional $\mathrm{Gr}(2, 4)$, as expected from two equations $d_2=d_1=0$): $X=0$, and the closures of the parts with $X\neq0$ of each section.

### $\mathcal{C}_1$: parity symmetric ensembles, $X=0$

One even and one odd orbital,

$$
    \vec{v} = \cos\alpha\,h_0+\sin\alpha\,h_2, \qquad \vec{w} = \cos\beta\,h_1+\sin\beta\,h_3, \qquad \alpha, \beta\in[0, \pi[
$$

(a torus), plus the two isolated points $\{\vec{v}, \vec{w}\}=\{h_0, h_2\}$ and $\{h_1, h_3\}$. Lies in both sections.

### $\mathcal{C}_2$: one particle per parity, $\operatorname{tr}E=1$

$\operatorname{tr}E=1$ forces $|s_1|=|s_2|$, so $X$ is a multiple of an orthogonal matrix. $\left\langle M, X\right\rangle=0$ leaves two of them, a rotation and a reflection:

$$
    Q_R = \frac{1}{\sqrt{102-30\sqrt{3}}}\begin{pmatrix}
        3\sqrt{2} & 3-5\sqrt{3} \\
        5\sqrt{3}-3 & 3\sqrt{2}
    \end{pmatrix}, \qquad
    Q_S = \frac{1}{\sqrt{102+30\sqrt{3}}}\begin{pmatrix}
        3\sqrt{2} & -3-5\sqrt{3} \\
        -3-5\sqrt{3} & -3\sqrt{2}
    \end{pmatrix}
$$

For $Q\in\{Q_R, Q_S\}$ ($Q^T$ maps even coefficients $(c_0, c_2)$ to odd ones $(c_1, c_3)$):

$$
    \begin{aligned}
        \vec{v} &= \cos\theta\,\vec{e}+\sin\theta\,Q^T\vec{e} \\
        \vec{w} &= \sin\theta\,\vec{e}_\perp+\cos\theta\,Q^T\vec{e}_\perp
    \end{aligned} \qquad \vec{e}=\cos\alpha\,h_0+\sin\alpha\,h_2, \quad \vec{e}_\perp=-\sin\alpha\,h_0+\cos\alpha\,h_2
$$

In $\rho$ each $Q$ gives a sphere: with $\vec{n}\in S^2$

$$
    \rho = \frac{1}{2}\begin{pmatrix}
        I+n_1\sigma_z+n_2\sigma_x & n_3Q \\
        n_3Q^T & I-Q^T(n_1\sigma_z+n_2\sigma_x)Q
    \end{pmatrix}
$$

The equator $n_3=0$ is the curve $\vec{o}=Q^T\vec{e}_\perp$ in the torus $\mathcal{C}_1$.

### $\mathcal{C}_3$: locked odd part, $\left\langle L, X\right\rangle=0$

$\left\langle M, X\right\rangle=\left\langle L, X\right\rangle=0$ confines $X$ to a fixed plane, parametrised by its lower row $(x, y)=(\rho_{21}, \rho_{23})$:

$$
    X = x\underbrace{\begin{pmatrix}
        -\sqrt{2} & -\sqrt{3} \\
        1 & 0
    \end{pmatrix}}_N+y\underbrace{\begin{pmatrix}
        \frac{5\sqrt{3}}{3} & \sqrt{2} \\
        0 & 1
    \end{pmatrix}}_F, \qquad \det X = \sqrt{3}x^2-2\sqrt{2}xy+\frac{5\sqrt{3}}{3}y^2>0
$$

Valid ensembles need singular values $\sigma_1\geq\sigma_2$ of $X$ with $\sigma_1\leq\frac{1}{2}$ (a disk $D$ in the $(x, y)$-plane). $\det X>0$ and $X$ is never a multiple of an orthogonal matrix in this plane, so for $X\neq0$ the singular value decomposition $X=\sigma_1\vec{e}_1\vec{o}_1^T+\sigma_2\vec{e}_2\vec{o}_2^T$ is unique and

$$
    \begin{aligned}
        \vec{v} &= \cos\theta_1\vec{e}_1+\sin\theta_1\vec{o}_1 \\
        \vec{w} &= \cos\theta_2\vec{e}_2+\sin\theta_2\vec{o}_2
    \end{aligned} \qquad \sin2\theta_k = 2\sigma_k, \quad \theta_k\in\left\{\frac{\arcsin2\sigma_k}{2}, \frac{\pi}{2}-\frac{\arcsin2\sigma_k}{2}\right\}
$$

Four sign choices, i.e. four copies of $D$, glued pairwise along the rim $\sigma_1=\frac{1}{2}$. Basis free:

$$
    \rho = \frac{1}{2}\begin{pmatrix}
        I+S & 2X \\
        2X^T & I-X^{-1}SX
    \end{pmatrix}, \qquad S^2 = I-4XX^T
$$

with any of the four square roots $S$. Towards $X\to0$ the sheets end in $\{h_0, h_2\}$, $\{h_1, h_3\}$, or on the curve $\tilde{\Gamma}=0$ (see below) in the torus $\mathcal{C}_1$.

## In terms of the density

Both $\left\langle M, X\right\rangle$ and $\left\langle L, X\right\rangle$ are density functionals, combinations of the odd coefficients:

$$
    \begin{aligned}
        \left\langle M, X\right\rangle=0 &\quad\Leftrightarrow\quad 15g_1=4\sqrt{30}g_5 &&\mid d_2=0 \\
        \left\langle L, X\right\rangle=\frac{g_3}{2}-\frac{2\sqrt{5}}{5}g_5=0 &\quad\Leftrightarrow\quad 5g_3=4\sqrt{5}g_5
    \end{aligned}
$$

$\operatorname{tr}E$ is not: no combination of $g_0, \dots, g_6$ equals $\rho_{00}+\rho_{22}$. So

- $\mathcal{C}_1\cup\mathcal{C}_3$ are the densities whose odd part is locked to one direction, $(g_1, g_3, g_5)\parallel(4\sqrt{30}, 12\sqrt{5}, 15)$. Every even density ($g_1=g_3=g_5=0$) collapses, because $d_2, d_1, d_0$ are odd polynomials.
- On $\mathcal{C}_3$ additionally an even functional vanishes:
    
    $$
        \tilde{\Gamma} = \frac{\sqrt{2}}{4}g_2-\frac{\sqrt{6}}{6}g_4+\frac{\sqrt{5}}{10}g_6 = \frac{\sqrt{2}}{2}\rho_{02}+\frac{\rho_{11}-\rho_{33}}{2}-\frac{\sqrt{6}}{6}\rho_{13} = \frac{u_1-u_2}{4}\Gamma
    $$
    
    So $\vec{g}(\mathcal{C}_3)$ lies in three hyperplanes, $\vec{g}(\mathcal{C}_1)$ in $g_1=g_3=g_5=0$.
- $\vec{g}(\mathcal{C}_2)$ lies in the hyperplane $d_2=0$ and in no other (its affine span is 5-dimensional).
- An even density does not imply a parity symmetric ensemble: $X\in\mathbb{R}N$ (a curve inside $\mathcal{C}_3$) also gives $g_1=g_3=g_5=0$.

## Properties

### Intersections

- $\mathcal{C}_1\cap\mathcal{C}_2$: two circles in the torus, $\vec{o}=Q_R^T\vec{e}_\perp$ and $\vec{o}=Q_S^T\vec{e}_\perp$.
- $\mathcal{C}_1\cap\mathcal{C}_3$: the curve $\tilde{\Gamma}=0$ in the torus.
- $\mathcal{C}_2\cap\mathcal{C}_3$: only inside $\mathcal{C}_1$ ($Q_R, Q_S$ are not in the plane of $\mathcal{C}_3$), finitely many points.

### Uniqueness

The collapse is a weakness of the polynomial, not an ambiguity of the physics. Random points of all three pieces have no second ensemble with the same $\vec{g}$, real or complex (distance to the double point locus $\geq1.6\cdot10^{-3}$, median $2\cdot10^{-2}$ to $8\cdot10^{-2}$). There $T$ is unique; the monic cubic and quartic still determine it.

The Cramer picks behave differently on the three pieces. On $\mathcal{C}_1$ and $\mathcal{C}_2$ the Cramer matrix $C(\vec{g})$ generically has full rank 3, so the picks still work there. $\mathcal{C}_3$ is exactly where $\operatorname{rank}C(\vec{g})\leq1$, so all four picks give $0/0$ as well (see [T splitting](t_splitting.md#in-terms-of-the-density)).

### Overlap with splitting

Where $T$ splits into $T_P\neq T_Q$ both are roots, so by Vieta

$$
    d_1 = -d_2(T_P+T_Q), \qquad d_0 = d_2T_PT_Q
$$

(verified to $10^{-14}$). The quadratic is $d_2(T-T_P)(T-T_Q)$ there and collapses exactly where $d_2=0$:

$$
    \mathcal{C}\cap\{\text{splitting}\} = \{\text{splitting}\}\cap\{d_2=0\}
$$

This is 1-dimensional, not a finite set. Found numerically inside $\mathcal{C}_1$ (pairs of parity symmetric ensembles with the same even density but different $T$) and inside $\mathcal{C}_3$; none in $\mathcal{C}_2$. So the three sampling regions are not disjoint (see [T splitting](t_splitting.md)).

## Sampling

The parametrisations above give exact samplers directly:

| piece | parameters | construction |
|---|---|---|
| $\mathcal{C}_1$ | $\alpha, \beta\in[0, \pi[$ | $\vec{v}=\vec{e}(\alpha)$, $\vec{w}=\vec{o}(\beta)$ |
| $\mathcal{C}_2$ | $\vec{n}\in S^2$, $Q\in\{Q_R, Q_S\}$ | Clifford sphere |
| $\mathcal{C}_3$ | $(x, y)\in D$, 4 signs | $X=xN+yF$, SVD |

!!! danger "Measure"
    
    Which distribution on the pieces? Uniform in the parameters is easy but arbitrary. Canonical is the surface (Hausdorff) measure that Haar on $\mathrm{Gr}(2, 4)$ induces: weight the parameter density by $\sqrt{\det J^TJ}$ of the map parameters $\to\rho$, then reject. Haar conditioned on $|d_2|, |d_1|<\epsilon$ is different again (co-area factor $1/\sqrt{\det\nabla d\,\nabla d^T}$).

!!! danger "Near collapse"
    
    For test data the $\epsilon$-neighbourhood of $\mathcal{C}$ is probably more interesting than $\mathcal{C}$ itself (ill-conditioned roots).
