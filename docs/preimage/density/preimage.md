# Preimage

## Objective

Find a parametrised and explicit form for

$$
    \mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n] = \left\{\Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N) \mid P[n](\Phi)\right\}
$$

## Approach

### Spheres

For a given $c\in\mathbb{R}_0^+$ all $a, b\in\mathbb{R}$ with $a^2+b^2=c$ are

$$
    \begin{aligned}
        a &= \sqrt{c}\cos\alpha \\
        b &= \sqrt{c}\sin\alpha
    \end{aligned} \qquad \alpha\in\mathbb{R}.
$$

For a given $c\in\mathbb{R}_0^+$ all $a, b\in\mathbb{C}$ with $|a|^2+|b|^2=c$ are

$$
    \begin{aligned}
        a &= e^{i\theta_a}\sqrt{c}\cos\alpha \\
        b &= e^{i\theta_b}\sqrt{c}\sin\alpha
    \end{aligned} \qquad \theta_a, \theta_b, \alpha \in\mathbb{R}.
$$

This generalises to the unit sphere in $\mathbb{K}^N$:

$$
    S(\mathbb{K}^N)=\left\{u\in\mathbb{K}^N \mid \sum_{k=1}^N|u_k|^2=1\right\} \qquad S(\mathbb{R}^N)=S^{N-1} \qquad S(\mathbb{C}^N)\cong S^{2N-1}
$$

where a complex unit vector can always be written as a real unit vector with individual phases

$$
    \begin{pmatrix}
        u_1 \\
        u_2 \\
        \vdots
    \end{pmatrix} = \begin{pmatrix}
        e^{i\theta_1}v_1 \\
        e^{i\theta_2}v_2 \\
        \vdots
    \end{pmatrix} \qquad u\in S(\mathbb{C}^N), \ v\in S(\mathbb{R}^N), \ \theta\in\mathbb{R}^N
$$

??? note "Proof"

    TODO.
    
    Complex factoring $z=|z|\angle\arg z$ is a bijection.

### Wavefunctions

For wavefunctions the free parameters just have to be stretched over the whole position space for the pointwise density condition $P[n]$ to hold (almost?) everywhere:

$$
    \phi_k(x)=\sqrt{n(x)}u_k(x) \qquad u:\mathbb{R}^d\to S(\mathbb{K}^N)
$$

## Solution

!!! tip "Ensembles"

    $$
        \begin{aligned}
            \mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n] &= \left\{\sqrt{n}\{u_k\}_{k=1}^N \mid u:\mathbb{R}^d\to S(\mathbb{K}^N) \ \text{measurable}\right\} \\
            \mathbf\Phi(\mathbb{R}^d, \mathbb{C}, N)[n] &= \left\{\sqrt{n}\left\{u_k\right\}_{k=1}^N\mid u:\mathbb{R}^d\to S(\mathbb{C}^N) \ \text{measurable}\right\} \\
            &= \left\{\sqrt{n}\left\{e^{i\theta_k}v_k\right\}_{k=1}^N\mid v:\mathbb{R}^d\to S(\mathbb{R}^N), \ \theta:\mathbb{R}^d\to\mathbb{R}^N \ \text{measurable}\right\} \\
            \mathbf\Phi(\mathbb{R}^d, \mathbb{R}, N)[n] &= \left\{\sqrt{n}\left\{v_k\right\}_{k=1}^N\mid v:\mathbb{R}^d\to S(\mathbb{R}^N) \ \text{measurable}\right\}
        \end{aligned} \qquad N\in\mathbb{N}^+
    $$

with the one dimensional real two particle sub case

$$
    \mathbf{\Phi}(\mathbb{R}, \mathbb{R}, 2)[n] = \left\{\sqrt{n(x)}\begin{Bmatrix}
        \cos\alpha(x), \\
        \sin\alpha(x)
    \end{Bmatrix} \mid \alpha:\mathbb{R}\to\mathbb{R} \ \text{measurable}\right\}
$$

and the empty ensembles from before

$$
    \mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, 0)[n] = \begin{cases}
        \{\{\}\} & n=0 \\
        \{\} & n\neq0
    \end{cases}
$$

??? note "Proof"

    $$
        \begin{aligned}
            \int_{\mathbb{R}^d}|\phi_k(x)|^2\,\mathrm{d}^dx &= \int_{\mathbb{R}^d}n(x)|u_k(x)|^2\,\mathrm{d}^dx &&\mid |u|=1 \ \Rightarrow \ |u_k|^2\leq1 \\
            &\leq \int_{\mathbb{R}^d}n(x)\,\mathrm{d}^dx \\
            &< \infty \\
            &\Rightarrow \ \phi_k\in L^2(\mathbb{R}^d, \mathbb{K})
        \end{aligned}
    $$
    
    $$
        \begin{aligned}
            \mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n] &= \left\{\Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N) \mid P[n](\Phi)\right\} &&\mid P[n](\Phi) \ \Leftrightarrow \ D(\Phi)=n \ \Leftrightarrow \ \sum_{\phi\in\Phi}|\phi|^2=n \\
            &= \left\{\Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N) \mid \sum_{\phi\in\Phi}|\phi|^2=n\right\} &&\mid \sum_{\phi\in\Phi}|\phi|^2=n \ \Leftrightarrow \ \phi_k=\sqrt{n}u_k, \ u\in S(\mathbb{K}^N) \\
            &= \left\{\{\sqrt{n}u_k\}_{k=1}^N \mid u:\mathbb{R}^d\to S(\mathbb{K}^N) \ \text{measurable}\right\}
        \end{aligned}
    $$

here the difference of $\mathcal{T}(\mathbb{R}^d, \mathbb{R}, 1)[n]$ being discrete and $\mathcal{T}(\mathbb{R}^d, \mathbb{C}, N\geq1)[n]$ & $\mathcal{T}(\mathbb{R}^d, \mathbb{R}, N\geq2)[n]$ being continuous becomes visible: If there is only one real particle, $u:\mathbb{R}^d\to\{-1, +1\}$ is discrete. A phase jump in a dense region of $n$ introduces a discontinuity that results in infinite kinetic energy. All other configurations have more degrees of freedom to introduce gentle phases.
