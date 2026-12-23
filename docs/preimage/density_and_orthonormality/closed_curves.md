# Closed Curves

## Objective

Find a geometric picture of $\mathbf{\Phi}(\mathbb{R}, \mathbb{R}, 2)[n]_\perp$ and its kinetic energies.

For simplicity let $n>0$ and $T_W[n]<\infty$ (zeros of $n$ are discussed [below](#zeros)).

## Approach

Measure the position by how much density lies to the left, the *quantile coordinate*

$$
    t = s(x) = \int_{-\infty}^xn(y)\,\mathrm{d}y\in\left]0, 2\right[ \qquad \tilde{n}(t) = n\left(s^{-1}(t)\right) \qquad \theta(t) = 2\alpha\left(s^{-1}(t)\right)
$$

($s$ is continuous and strictly increasing, so a bijection $\mathbb{R}\to\left]0, 2\right[$). The real orthonormality constraint from [Preimage](preimage.md#solution) becomes

$$
    \begin{aligned}
        &\int_\mathbb{R}n(x)e^{2i\alpha(x)}\,\mathrm{d}x &&\mid t\overset{!}{=}s(x), \ \frac{\mathrm{d}t}{\mathrm{d}x}=n(x), \ 2\alpha(x)=\theta(t) \\
        &= \int_0^2e^{i\theta(t)}\,\mathrm{d}t
    \end{aligned}
$$

The density dropped out! Reading $e^{i\theta(t)}$ as the unit tangent of a planar curve

$$
    \gamma(t) = \int_0^te^{i\theta(\tau)}\,\mathrm{d}\tau \qquad |\gamma'(t)|=1
$$

of length $2$, the constraint $\int_0^2e^{i\theta(t)}\,\mathrm{d}t=0$ just says $\gamma(2)=\gamma(0)$: the curve is closed. $\theta$ is its tangent angle and $\kappa=\theta'$ its curvature.

The kinetic energy (form from [Kinetic Energy - Elements](kinetic_energy.md#elements)) becomes

$$
    \begin{aligned}
        &\frac{1}{2}\int_\mathbb{R}n(x)\alpha'(x)^2\,\mathrm{d}x &&\mid \alpha(x)=\frac{1}{2}\theta(s(x)), \ \alpha'(x)=\frac{1}{2}\theta'(s(x))n(x) \\
        &= \frac{1}{8}\int_\mathbb{R}n(x)^3\theta'(s(x))^2\,\mathrm{d}x &&\mid t\overset{!}{=}s(x), \ \frac{\mathrm{d}t}{\mathrm{d}x}=n(x), \ n(x)=\tilde{n}(t) \\
        &= \frac{1}{8}\int_0^2\tilde{n}(t)^2\theta'(t)^2\,\mathrm{d}t &&\mid \kappa=\theta' \\
        &= \frac{1}{8}\int_0^2\tilde{n}(t)^2\kappa(t)^2\,\mathrm{d}t
    \end{aligned}
$$

## Solution

!!! tip "Closed curves"

    Two real orthonormal particles are closed curves of length $2$:
    
    $$
        \mathbf{\Phi}(\mathbb{R}, \mathbb{R}, 2)[n]_\perp = \left\{\sqrt{n}\begin{Bmatrix}
            \cos\frac{\theta\circ s}{2}, \\
            \sin\frac{\theta\circ s}{2}
        \end{Bmatrix} \mid \theta:\left]0, 2\right[\to\mathbb{R}, \ \gamma(t)=\int_0^te^{i\theta(\tau)}\,\mathrm{d}\tau, \ \gamma(2)=0\right\}
    $$
    
    with the kinetic energy
    
    $$
        \braket{\hat{T}}_\Phi = T_W[n]+\frac{1}{8}\int_0^2\tilde{n}(t)^2\kappa(t)^2\,\mathrm{d}t \qquad \kappa=\theta'
    $$
    
    for continuous $\theta$.

So the kinetic energy is $T_W[n]$ plus a *weighted bending energy* (Euler's elastica with weight $\tilde{n}^2$): bending is cheap where the density is thin.

The curve forgets jumps $\theta\mapsto\theta+2\pi k$, i.e. a common sign of both wavefunctions, which [cost infinite kinetic energy](kinetic_energy.md#jumps) where $n>0$. Swapping the two wavefunctions ($\theta\mapsto\pi-\theta$) or flipping the sign of one of them ($\theta\mapsto-\theta$) mirrors the curve.

??? note "Proof"

    - $\subseteq$: Every $\Phi$ has the form $\sqrt{n}\{\cos\alpha, \sin\alpha\}$ ([Preimage](preimage.md#solution)), and $\theta=2\alpha\circ s^{-1}$ gives $\alpha=\frac{\theta\circ s}{2}$ ($s$ bijective for $n>0$). Its curve is closed by the constraint (Approach).
    - $\supseteq$: Approach backwards.
    - Kinetic energy: Approach.

## Examples

![closed_curves](closed_curves.png)

[plot](closed_curves.py)

For the density of the first two Hermite functions ([Non-uniqueness](non_uniqueness.md)):

- Rotating the ensemble ([Preimage - Rotations](preimage.md#rotations)) $\alpha\mapsto\alpha+c$ rotates the curve by $2c$ around its starting point.
- The circle, $\kappa=\pi$ (circumference $2$, radius $\frac{1}{\pi}$), is $\theta=\pi t$, i.e. $\alpha=\frac{\pi}{2}s$: the [Explicit Construction](explicit_construction.md#two-particles) with $T_W[n]+\frac{\pi^2}{8}\int_0^2\tilde{n}(t)^2\,\mathrm{d}t=T_W[n]+\frac{\pi^2}{8}\int_\mathbb{R}n(x)^3\,\mathrm{d}x$.
- The $m$-fold circle, $\kappa=m\pi$, $m\in\mathbb{Z}\setminus\{0\}$, gives a whole ladder $T_W[n]+m^2\frac{\pi^2}{8}\int_\mathbb{R}n(x)^3\,\mathrm{d}x$.
- The Hermite ensemble $\theta=2\arctan\sqrt{2}x$ (in the plot rotated by $\pi$) is a teardrop, bending strongly in the thin tails ($t\to0, 2$, the tip) and where the density has its dip at $x=0$ ($t=1$, the top), with the lowest kinetic energy $1$ ([Ground State](../schroedinger/ground_state.md#examples)).

## Centrally symmetric curves

If the second half of the curve is the first half rotated by $\pi$, $\theta(t+1)=\theta(t)+\pi$, the curve closes automatically. In the original coordinates these are $\alpha=\frac{\pi}{2}s+\beta(s)$ with any $\beta$ of period $1$ (the [Twisting](kinetic_energy.md#twisting-two-real-particles) was one of them). The best one is explicit:

!!! tip "Centrally symmetric curves"

    $$
        \mathcal{T}(\mathbb{R}, \mathbb{R}, 2)[n]_\perp \supseteq \left[T_\text{sym}[n], \infty\right] \qquad T_\text{sym}[n] = T_W[n]+\frac{\pi^2}{8\int_0^1\frac{\mathrm{d}t}{\tilde{n}(t)^2+\tilde{n}(t+1)^2}}
    $$
    
    attained by the curvature
    
    $$
        \kappa(t) = \frac{\pi}{\tilde{n}(t)^2+\tilde{n}(t+1)^2}\left(\int_0^1\frac{\mathrm{d}\tau}{\tilde{n}(\tau)^2+\tilde{n}(\tau+1)^2}\right)^{-1} \qquad t\in[0, 1[, \ \kappa(t+1)=\kappa(t)
    $$

So curvature goes where the weight of both halves together is small. It always beats the circle, $T_\text{sym}[n]\leq T_W[n]+\frac{\pi^2}{8}\int_\mathbb{R}n(x)^3\,\mathrm{d}x$ (the circle is centrally symmetric), e.g. $T_\text{sym}[n]=1.057\dots$ for the Hermite density.

??? note "Proof"

    - Closed:
    
        $$
            \begin{aligned}
                &\int_0^2e^{i\theta(t)}\,\mathrm{d}t \\
                &= \int_0^1e^{i\theta(t)}+e^{i\theta(t+1)}\,\mathrm{d}t &&\mid \theta(t+1)=\theta(t)+\pi \\
                &= \int_0^1e^{i\theta(t)}\left(1+e^{i\pi}\right)\,\mathrm{d}t &&\mid e^{i\pi}=-1 \\
                &= 0
            \end{aligned}
        $$
    
    - Energy: $\kappa=\theta'$ has period $1$ and $\int_0^1\kappa(t)\,\mathrm{d}t=\theta(1)-\theta(0)=\pi$. With $w(t)=\tilde{n}(t)^2+\tilde{n}(t+1)^2$, which is continuous and positive on $[0, 1]$:
    
        $$
            \begin{aligned}
                &\frac{1}{8}\int_0^2\tilde{n}(t)^2\kappa(t)^2\,\mathrm{d}t &&\mid \kappa(t+1)=\kappa(t) \\
                &= \frac{1}{8}\int_0^1w(t)\kappa(t)^2\,\mathrm{d}t &&\mid \pi^2=\left(\int_0^1\sqrt{w}\kappa\frac{1}{\sqrt{w}}\,\mathrm{d}t\right)^2\leq\int_0^1w\kappa^2\,\mathrm{d}t\int_0^1\frac{\mathrm{d}t}{w} \ \text{(Cauchy-Schwarz)} \\
                &\geq \frac{\pi^2}{8\int_0^1\frac{\mathrm{d}t}{w(t)}}
            \end{aligned}
        $$
        
        with equality iff $\kappa\propto\frac{1}{w}$.
    
    - Interval: the centrally symmetric $\alpha=\frac{\pi}{2}s+\beta(s)$ form an affine family in $\beta$. Along $\beta_\text{best}+\lambda\sin2\pi t$ the energy is continuous in $\lambda$ and grows to $\infty$, so all of $\left[T_\text{sym}[n], \infty\right[$ is hit (intermediate value theorem), $\infty$ by [Jumps](kinetic_energy.md#jumps).

## Zeros

If $n$ vanishes on an interval, $s$ is constant there and the whole interval collapses into a single $t$ with weight $\tilde{n}(t)^2=0$: there the curve may have a corner for free.

Example: if $n$ vanishes around its median ($s=1$), the needle (straight out for $t\in[0, 1[$, sharp turn, straight back) has $\kappa=0$ everywhere else, so $\braket{\hat{T}}_\Phi=T_W[n]$. These are the split wavefunctions $\phi_1=\sqrt{n}1_{s<1}$, $\phi_2=\sqrt{n}1_{s>1}$, consistent with $\lambda_1[n]=0$ in the [Lower bound](kinetic_energy.md#lower-bound).

## Complex particles

For two complex particles the internal state $uu^\dagger=\frac{1}{2}(1+b\cdot\sigma)$ is described by its Bloch vector

$$
    b = \begin{pmatrix}
        2\Re\,u_1^*u_2 \\
        2\Im\,u_1^*u_2 \\
        |u_1|^2-|u_2|^2
    \end{pmatrix}\in S^2
$$

($\sigma$ the Pauli matrices; for real $u$, $b=(\sin2\alpha, 0, \cos2\alpha)^T$ stays in a plane).

!!! tip "Closed space curves"

    Two complex orthonormal particles are closed space curves $\Gamma(t)=\int_0^tb\left(s^{-1}(\tau)\right)\,\mathrm{d}\tau$ of length $2$, and
    
    $$
        T(\mathbb{R}, \mathbb{C}, 2)[n]_\perp = T_W[n]+\inf\left\{\frac{1}{8}\int_0^2\tilde{n}(t)^2\kappa(t)^2\,\mathrm{d}t \mid \Gamma:[0, 2]\to\mathbb{R}^3, \ \|\Gamma'\|_2=1, \ \Gamma(0)=\Gamma(2)\right\}
    $$
    
    with the curvature $\kappa=\|\Gamma''\|_2$. Real particles are the planar curves.

??? note "Proof"

    - Constraint: $\int_\mathbb{R}nuu^\dagger\,\mathrm{d}x=\frac{1}{2}\int_\mathbb{R}n\,\mathrm{d}x+\frac{1}{2}\left(\int_\mathbb{R}nb\,\mathrm{d}x\right)\cdot\sigma=1 \ \Leftrightarrow \ \int_\mathbb{R}nb\,\mathrm{d}x=0 \ \Leftrightarrow \ \Gamma(2)=0$ (same substitution as for planar curves).
    - Energy: from the [Lower bound](kinetic_energy.md#lower-bound) proof $\|u'u^\dagger+uu'^\dagger\|_2^2=2\|u'\|_2^2-2|u^\dagger u'|^2$, and $\|\frac{1}{2}b'\cdot\sigma\|_2^2=\frac{1}{2}\|b'\|_2^2$, so $\|u'\|_2^2=\frac{1}{4}\|b'\|_2^2+|u^\dagger u'|^2$.
    - The second term is removed by a common phase $u\mapsto e^{i\chi}u$ with $\chi'=i\,u^\dagger u'$ ($u^\dagger u'\in i\mathbb{R}$), which keeps density, orthonormality and $b$ (as in [Boosts](kinetic_energy.md#boosts)). The first term becomes the weighted bending energy as for planar curves.
