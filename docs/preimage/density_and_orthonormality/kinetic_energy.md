# Kinetic Energy

## Objective

Study the kinetic energy for the density & orthonormality restricted preimage

$$
    \mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp = \left\{\braket{\hat{T}}_\Phi \mid \Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp\right\}
$$

For $\|n\|_{L^1(\mathbb{R}^d, \mathbb{R}_0^+)}\neq N$ it is already known to be empty ([Squiggly Relations - Density & orthonormality](../squiggly_relations.md#density-orthonormality)), so let $\|n\|_{L^1(\mathbb{R}^d, \mathbb{R}_0^+)}=N\in\mathbb{N}^+$ on this whole page.

## Elements

Plugging the form found in [Preimage](preimage.md#solution) into the elements of [Density - Kinetic Energy](../density/kinetic_energy.md#elements) gives

$$
    \braket{\hat{T}}_\Phi = T_W[n]+\frac{1}{2}\int_{\mathbb{R}^d}n(x)\|\nabla u^T(x)\|_2^2\,\mathrm{d}^dx \qquad \int_{\mathbb{R}^d}n(x)u(x)u(x)^\dagger\,\mathrm{d}^dx=1
$$

and for two real particles, $u=\left(\cos\alpha, \sin\alpha\right)^T$, $\|\nabla u^T\|_2^2=\|\nabla\alpha\|_2^2\left(\sin^2\alpha+\cos^2\alpha\right)=\|\nabla\alpha\|_2^2$:

$$
    \braket{\hat{T}}_\Phi = T_W[n]+\frac{1}{2}\int_{\mathbb{R}^d}n(x)\|\nabla\alpha(x)\|_2^2\,\mathrm{d}^dx \qquad \int_{\mathbb{R}^d}n(x)e^{2i\alpha(x)}\,\mathrm{d}^dx=0
$$

So for $N\geq2$ orthonormality forbids a constant internal state $u$ ($\int nuu^\dagger=Nuu^\dagger$ would have rank $1$), and the extra term on top of $T_W[n]$ is the price for orthonormality.

The [rotations](preimage.md#rotations) don't change the kinetic energy, so $\alpha$ only matters up to a constant.

## Jumps

Flipping the sign of all wavefunctions on a half space, where there is density, costs infinite kinetic energy.

!!! tip "Jumps"

    $$
        \braket{\hat{T}}_\Phi<\infty \qquad \Rightarrow \qquad \braket{\hat{T}}_{\sigma\Phi}=\infty \qquad \sigma(x)=\text{sgn}(c-x_1)
    $$
    
    for every $c\in\mathbb{R}$ with $\liminf_{h\searrow0}\frac{1}{h}\int_{c-h}^cm(t)\,\mathrm{d}t>0$, where $m$ is the marginal along $x_1$ from [Explicit Construction](explicit_construction.md#any-number-of-particles-any-dimension). The flip keeps density & orthonormality:
    
    $$
        \Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp \qquad \Rightarrow \qquad \sigma\Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp
    $$

By Lebesgue's differentiation theorem almost every $c$ with $m(c)>0$ qualifies, and as $\int_\mathbb{R}m(t)\,\mathrm{d}t=N>0$ there are such $c$.

??? note "Proof"

    - $\sigma\Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp$:
    
        $$
            |\sigma\phi|^2=\sigma^2|\phi|^2=|\phi|^2 \qquad \braket{\sigma\phi_k|\sigma\phi_l}_{L^2(\mathbb{R}^d, \mathbb{K})}=\int_{\mathbb{R}^d}\sigma(x)^2\phi_k(x)^*\phi_l(x)\,\mathrm{d}^dx=\braket{\phi_k|\phi_l}_{L^2(\mathbb{R}^d, \mathbb{K})}
        $$
    
    - Difference quotients are bounded by the kinetic energy: for $\psi\in L^2(\mathbb{R}^d, \mathbb{K})$, $h>0$
    
        $$
            \begin{aligned}
                &\|\psi(\cdot+he_1)-\psi\|_{L^2(\mathbb{R}^d, \mathbb{K})}^2 &&\mid \text{Plancherel} \\
                &= \|\mathcal{F}[\psi(\cdot+he_1)-\psi]\|_{L^2(\mathbb{R}^d, \mathbb{C})}^2 &&\mid \mathcal{F}[\psi(\cdot+he_1)](k)=e^{ihk_1}\mathcal{F}[\psi](k) \\
                &= \int_{\mathbb{R}^d}\left|e^{ihk_1}-1\right|^2|\mathcal{F}[\psi](k)|^2\,\mathrm{d}^dk &&\mid \left|e^{iy}-1\right|^2=4\sin^2\frac{y}{2}\leq y^2, \ k_1^2\leq\|k\|_2^2 \\
                &\leq h^2\int_{\mathbb{R}^d}\|k\mathcal{F}[\psi](k)\|_2^2\,\mathrm{d}^dk &&\mid \braket{\hat{T}}_\psi=\frac{1}{2}\int_{\mathbb{R}^d}\|k\mathcal{F}[\psi](k)\|_2^2\,\mathrm{d}^dk \\
                &= 2h^2\braket{\hat{T}}_\psi
            \end{aligned}
        $$
    
    - On the slab $S_h=\{x\in\mathbb{R}^d \mid c-h<x_1<c\}$ the flip sits between $x$ and $x+he_1$: $\sigma(x)=+1$, $\sigma(x+he_1)=-1$, so
    
        $$
            \sigma\phi(x+he_1)-\sigma\phi(x)=-2\phi(x)-\left(\phi(x+he_1)-\phi(x)\right) \qquad x\in S_h
        $$
        
        and (sums over $\phi\in\Phi$, norms in $L^2(S_h, \mathbb{K})$ unless noted, small $h$)
        
        $$
            \begin{aligned}
                &2h^2\braket{\hat{T}}_{\sigma\Phi} \\
                &\qquad\mid \text{difference quotients above} \\
                &\qquad\mid S_h\subseteq\mathbb{R}^d \\
                &\geq \sum_\phi\|\sigma\phi(\cdot+he_1)-\sigma\phi\|^2 \\
                &\qquad\mid \text{flip on} \ S_h \\
                &= \sum_\phi\|2\phi+\left(\phi(\cdot+he_1)-\phi\right)\|^2 \\
                &\qquad\mid \|a+b\|\geq\|a\|-\|b\| \ \text{(in} \ L^2(S_h, \mathbb{K})^N\text{)} \\
                &\geq \left(2\sqrt{\sum_\phi\|\phi\|^2}-\sqrt{\sum_\phi\|\phi(\cdot+he_1)-\phi\|_{L^2(\mathbb{R}^d, \mathbb{K})}^2}\right)^2 \\
                &\qquad\mid \sum_\phi\|\phi\|_{L^2(S_h, \mathbb{K})}^2=\int_{S_h}n(x)\,\mathrm{d}^dx=\int_{c-h}^cm(t)\,\mathrm{d}t \\
                &\qquad\mid \text{difference quotients above} \\
                &\geq \left(2\sqrt{\int_{c-h}^cm(t)\,\mathrm{d}t}-\sqrt{2h^2\braket{\hat{T}}_\Phi}\right)^2
            \end{aligned}
        $$
        
        Dividing by $2h^2$
        
        $$
            \braket{\hat{T}}_{\sigma\Phi} \geq \left(\sqrt{\frac{2}{h}\cdot\frac{1}{h}\int_{c-h}^cm(t)\,\mathrm{d}t}-\sqrt{\braket{\hat{T}}_\Phi}\right)^2 \xrightarrow{h\searrow0} \infty
        $$
        
        because $\frac{1}{h}\int_{c-h}^cm(t)\,\mathrm{d}t$ stays above some $\mu>0$ and $\braket{\hat{T}}_\Phi<\infty$.

## Lower bound

Define the *spectral gap* of a density as the best constant of the weighted Poincaré inequality

$$
    \lambda_1[n] = \inf\left\{\frac{\int_{\mathbb{R}^d}n(x)\|\nabla f(x)\|_2^2\,\mathrm{d}^dx}{\int_{\mathbb{R}^d}n(x)|f(x)-\bar{f}|^2\,\mathrm{d}^dx} \mid f:\mathbb{R}^d\to\mathbb{C} \ \text{non-constant on} \ \text{supp}\,n\right\} \qquad \bar{f}=\frac{1}{N}\int_{\mathbb{R}^d}n(x)f(x)\,\mathrm{d}^dx
$$

so that $\lambda_1[n]\int_{\mathbb{R}^d}n|f-\bar{f}|^2\leq\int_{\mathbb{R}^d}n\|\nabla f\|_2^2$. For nice $n$ it is the smallest non-zero eigenvalue of $-\frac{1}{n}\nabla\cdot(n\nabla)$, e.g.

- $\lambda_1[n]=2$ for $n\propto e^{-x^2}$ ($-\frac{1}{n}(nf')'=-f''+2xf'$ has the Hermite polynomials as eigenfunctions with eigenvalues $0, 2, 4, \dots$),
- $\lambda_1[n]=0$ if $\text{supp}\,n$ falls apart into two pieces ($f$ constant on each piece).

!!! tip "Lower bound"

    $$
        T(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp \geq T_W[n]+\frac{N-1}{4}\lambda_1[n]
    $$

Orthonormality forces the internal state to vary, and varying where there is density costs.

??? note "Proof"

    The internal state $uu^\dagger$ is projector valued, $\|u\|_2=1$, with $n$-weighted mean $\overline{uu^\dagger}=\frac{1}{N}\int_{\mathbb{R}^d}nuu^\dagger\,\mathrm{d}^dx=\frac{1}{N}$ ([Preimage](preimage.md#solution)). Matrix norms $\|A\|_2^2=\text{tr}\,A^\dagger A$ are entrywise.
    
    $$
        \begin{aligned}
            &\lambda_1[n](N-1) &&\mid \int_{\mathbb{R}^d}n(x)\,\mathrm{d}^dx=N \\
            &= \lambda_1[n]\int_{\mathbb{R}^d}n(x)\left(1-\frac{1}{N}\right)\,\mathrm{d}^dx &&\mid \left\|uu^\dagger-\frac{1}{N}\right\|_2^2=\text{tr}\,uu^\dagger uu^\dagger-\frac{2}{N}\text{tr}\,uu^\dagger+\frac{\text{tr}\,1}{N^2}=1-\frac{2}{N}+\frac{1}{N} \\
            &= \lambda_1[n]\int_{\mathbb{R}^d}n(x)\left\|u(x)u(x)^\dagger-\frac{1}{N}\right\|_2^2\,\mathrm{d}^dx &&\mid \overline{uu^\dagger}=\frac{1}{N}, \ \text{Poincaré for every entry} \\
            &\leq \int_{\mathbb{R}^d}n(x)\left\|\nabla\left(u(x)u(x)^\dagger\right)\right\|_2^2\,\mathrm{d}^dx &&\mid \|\partial_j(uu^\dagger)\|_2^2=2\|\partial_ju\|_2^2+2\Re\left(u^\dagger\partial_ju\right)^2, \ u^\dagger\partial_ju\in i\mathbb{R} \\
            &\leq 2\int_{\mathbb{R}^d}n(x)\|\nabla u^T(x)\|_2^2\,\mathrm{d}^dx &&\mid \text{Elements} \\
            &= 4\left(\braket{\hat{T}}_\Phi-T_W[n]\right)
        \end{aligned}
    $$
    
    with
    
    - $\text{tr}\,uu^\dagger uu^\dagger=(u^\dagger u)^2=1$ and $\text{tr}\,uu^\dagger=u^\dagger u=1$,
    - $\|\partial_j(uu^\dagger)\|_2^2=\text{tr}\left(\partial_juu^\dagger+u\partial_ju^\dagger\right)^2=2\partial_ju^\dagger\partial_ju+\left(u^\dagger\partial_ju\right)^2+\left(\partial_ju^\dagger u\right)^2$ using $u^\dagger u=1$,
    - $0=\partial_j(u^\dagger u)=2\Re\,u^\dagger\partial_ju$, so $\left(u^\dagger\partial_ju\right)^2\leq0$.
    
    For $\lambda_1[n]=0$ the bound is just the one of [Density - Kinetic Energy](../density/kinetic_energy.md#sets).

### Two real particles in one dimension

For two real particles in one dimension the bound can be tightened with the angle $\alpha$:

!!! tip "Lower bound"

    $$
        T(\mathbb{R}, \mathbb{R}, 2)[n]_\perp \geq T_W[n]+\frac{\pi^2}{16}\lambda_1[n]
    $$

??? note "Proof"

    A parabola is above the cosine
    
    $$
        \frac{\pi^2}{16}-\frac{\pi}{4}\cos2y \leq y^2 \qquad y\in\mathbb{R}
    $$
    
    because $f(y)=y^2-\frac{\pi^2}{16}+\frac{\pi}{4}\cos2y$ is even with $f'(y)=2y-\frac{\pi}{2}\sin2y\leq0$ on $\left[0, \frac{\pi}{4}\right]$ ($\sin z\geq\frac{2}{\pi}z$ on $\left[0, \frac{\pi}{2}\right]$), $f'(y)\geq0$ on $\left[\frac{\pi}{4}, \infty\right[$ ($2y\geq\frac{\pi}{2}$) and $f\left(\frac{\pi}{4}\right)=0$.
    
    With $y=\alpha(x)-c$ for any $c\in\mathbb{R}$:
    
    $$
        \begin{aligned}
            &\frac{\pi^2}{8} &&\mid \int_\mathbb{R}n(x)\,\mathrm{d}x=2 \\
            &= \int_\mathbb{R}n(x)\frac{\pi^2}{16}\,\mathrm{d}x &&\mid \int_\mathbb{R}n(x)\cos2(\alpha(x)-c)\,\mathrm{d}x=\Re\,e^{-2ic}\int_\mathbb{R}n(x)e^{2i\alpha(x)}\,\mathrm{d}x=0 \\
            &= \int_\mathbb{R}n(x)\left(\frac{\pi^2}{16}-\frac{\pi}{4}\cos2(\alpha(x)-c)\right)\,\mathrm{d}x &&\mid \text{parabola above cosine} \\
            &\leq \int_\mathbb{R}n(x)(\alpha(x)-c)^2\,\mathrm{d}x &&\mid c\overset{!}{=}\bar{\alpha}, \ \text{Poincaré} \\
            &\leq \frac{1}{\lambda_1[n]}\int_\mathbb{R}n(x)\alpha'(x)^2\,\mathrm{d}x &&\mid \text{Elements} \\
            &= \frac{2}{\lambda_1[n]}\left(\braket{\hat{T}}_\Phi-T_W[n]\right)
        \end{aligned}
    $$

For the density of the first two Hermite functions this gives $T_W[n]+\frac{\pi^2}{16}\lambda_1[n]\approx0.906$, close to the true $T(\mathbb{R}, \mathbb{R}, 2)[n]_\perp=1$ ([Non-uniqueness](non_uniqueness.md#discussion)).

## Upper bound

!!! tip "Upper bound"

    $$
        T(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp \leq T_W[n]+\frac{\pi^2(N^2-1)}{6N^2}\int_\mathbb{R}m(t)^3\,\mathrm{d}t \leq \left(1+\frac{\pi^2(N^2-1)}{3}\right)T_W[n]
    $$
    
    In particular $T(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp<\infty \ \Leftrightarrow \ T_W[n]<\infty$.

??? note "Proof"

    The first inequality is the [Explicit Construction](explicit_construction.md#any-number-of-particles-any-dimension). For the second the marginal is bounded by the von Weizsäcker energy:
    
    $$
        \begin{aligned}
            &m(t) &&\mid m(t)=\int_{-\infty}^tm'(\tau)\,\mathrm{d}\tau=-\int_t^\infty m'(\tau)\,\mathrm{d}\tau \\
            &\leq \frac{1}{2}\int_\mathbb{R}|m'(\tau)|\,\mathrm{d}\tau &&\mid m'(\tau)=\int_{\mathbb{R}^{d-1}}\partial_1n(\tau, y)\,\mathrm{d}^{d-1}y, \ \partial_1n=2\sqrt{n}\,\partial_1\sqrt{n} \\
            &\leq \int_{\mathbb{R}^d}\sqrt{n(x)}\left|\partial_1\sqrt{n(x)}\right|\,\mathrm{d}^dx &&\mid \text{Cauchy-Schwarz} \\
            &\leq \left\|\sqrt{n}\right\|_{L^2(\mathbb{R}^d, \mathbb{R})}\left\|\partial_1\sqrt{n}\right\|_{L^2(\mathbb{R}^d, \mathbb{R})} &&\mid \left\|\sqrt{n}\right\|_{L^2(\mathbb{R}^d, \mathbb{R})}^2=N, \ \left\|\partial_1\sqrt{n}\right\|_{L^2(\mathbb{R}^d, \mathbb{R})}^2\leq\left\|\nabla\sqrt{n}\right\|_{L^2(\mathbb{R}^d, \mathbb{R}^d)}^2=2T_W[n] \\
            &\leq \sqrt{2NT_W[n]}
        \end{aligned}
    $$
    
    so $m$ is bounded (and continuous, as an integral of $m'$) and
    
    $$
        \int_\mathbb{R}m(t)^3\,\mathrm{d}t \leq \sup_tm(t)^2\int_\mathbb{R}m(t)\,\mathrm{d}t \leq 2NT_W[n]\cdot N
    $$
    
    $\Leftrightarrow$: $T_W[n]\leq T(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp$ from the lower bound.

## Minimum

!!! tip "Minimum"

    The infimum is attained:
    
    $$
        T(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp = \min\mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp
    $$

??? note "Proof"

    For $T_W[n]=\infty$ all elements are $\infty$ ([Sets](#sets)). Otherwise take $\Phi_j\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp$ with $\braket{\hat{T}}_{\Phi_j}\to T(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp<\infty$ ([Upper bound](#upper-bound)).
    
    - Tails are uniformly small: $|\phi_{k,j}|^2\leq n$, so $\int_{\|x\|_2>R}|\phi_{k,j}(x)|^2\,\mathrm{d}^dx\leq\int_{\|x\|_2>R}n(x)\,\mathrm{d}^dx\to0$ for $R\to\infty$, independent of $j$.
    - Bounded kinetic energy and norm give a subsequence converging in $L^2$ on every ball (Rellich-Kondrachov, [Lieb & Loss, Analysis, Theorem 8.6](https://bookstore.ams.org/gsm-14)).
    - Together (diagonal subsequence) $\phi_{k,j}\to\phi_k$ in $L^2(\mathbb{R}^d, \mathbb{K})$.
    - The limit is in $\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp$: inner products are continuous, so it is orthonormal, and $\sum_k|\phi_{k,j}|^2\to\sum_k|\phi_k|^2$ in $L^1$, so its density is $n$.
    - The kinetic energy can only drop in the limit: $\mathcal{F}[\phi_{k,j}]\to\mathcal{F}[\phi_k]$ in $L^2$ (Plancherel), almost everywhere along a further subsequence, and Fatou's lemma gives $\int\|k\mathcal{F}[\phi_k](k)\|_2^2\,\mathrm{d}^dk\leq\liminf_j\int\|k\mathcal{F}[\phi_{k,j}](k)\|_2^2\,\mathrm{d}^dk$.
    
    So $\braket{\hat{T}}_\Phi\leq T(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp$ for the limit $\Phi$, hence equality.

## Boosts

Complex ensembles can be given a common momentum:

!!! tip "Boosts"

    $$
        \Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{C}, N)[n]_\perp \qquad \Rightarrow \qquad \begin{aligned}
            e^{i\lambda x_1}\Phi &\in \mathbf{\Phi}(\mathbb{R}^d, \mathbb{C}, N)[n]_\perp \\
            \braket{\hat{T}}_{e^{i\lambda x_1}\Phi} &= \braket{\hat{T}}_\Phi+\lambda\braket{\hat{P}_1}_\Phi+\frac{N}{2}\lambda^2
        \end{aligned} \qquad \lambda\in\mathbb{R}
    $$
    
    with $\braket{\hat{P}_1}_\Phi=\sum_{\phi\in\Phi}\int_{\mathbb{R}^d}k_1|\mathcal{F}[\phi](k)|^2\,\mathrm{d}^dk$ (finite if $\braket{\hat{T}}_\Phi$ is, $|k_1|\leq\frac{1+\|k\|_2^2}{2}$).

??? note "Proof"

    A common phase keeps density and orthonormality:
    
    $$
        \left|e^{i\lambda x_1}\phi\right|^2=|\phi|^2 \qquad \Braket{e^{i\lambda x_1}\phi_k|e^{i\lambda x_1}\phi_l}_{L^2(\mathbb{R}^d, \mathbb{C})}=\int_{\mathbb{R}^d}e^{-i\lambda x_1}e^{i\lambda x_1}\phi_k(x)^*\phi_l(x)\,\mathrm{d}^dx=\braket{\phi_k|\phi_l}_{L^2(\mathbb{R}^d, \mathbb{C})}
    $$
    
    and for every $\phi\in\Phi$
    
    $$
        \begin{aligned}
            &\braket{\hat{T}}_{e^{i\lambda x_1}\phi} &&\mid \braket{\hat{T}}_\phi=\frac{1}{2}\int_{\mathbb{R}^d}\|k\mathcal{F}[\phi](k)\|_2^2\,\mathrm{d}^dk, \ \mathcal{F}[e^{i\lambda x_1}\phi](k)=\mathcal{F}[\phi](k-\lambda e_1) \\
            &= \frac{1}{2}\int_{\mathbb{R}^d}\|k\|_2^2|\mathcal{F}[\phi](k-\lambda e_1)|^2\,\mathrm{d}^dk &&\mid k\overset{!}{=}k'+\lambda e_1 \\
            &= \frac{1}{2}\int_{\mathbb{R}^d}\|k'+\lambda e_1\|_2^2|\mathcal{F}[\phi](k')|^2\,\mathrm{d}^dk' &&\mid \|k'+\lambda e_1\|_2^2=\|k'\|_2^2+2\lambda k_1'+\lambda^2 \\
            &= \braket{\hat{T}}_\phi+\lambda\int_{\mathbb{R}^d}k_1'|\mathcal{F}[\phi](k')|^2\,\mathrm{d}^dk'+\frac{\lambda^2}{2}\|\mathcal{F}[\phi]\|_{L^2(\mathbb{R}^d, \mathbb{C})}^2 &&\mid \text{Plancherel}, \ \|\phi\|_{L^2(\mathbb{R}^d, \mathbb{C})}=1 \\
            &= \braket{\hat{T}}_\phi+\lambda\int_{\mathbb{R}^d}k_1|\mathcal{F}[\phi](k)|^2\,\mathrm{d}^dk+\frac{\lambda^2}{2}
        \end{aligned}
    $$
    
    Summing over the $N$ wavefunctions gives the result.

## Twisting two real particles

Real wavefunctions can't be boosted. For two of them the [explicit construction](explicit_construction.md#any-number-of-particles-any-dimension) can be twisted instead:

!!! tip "Twisting"

    $$
        \alpha_\lambda(x)=\frac{\pi}{2}M(x_1)+\lambda\sin2\pi M(x_1) \qquad \lambda\in\mathbb{R}
    $$
    
    always satisfies $\int_{\mathbb{R}^d}n(x)e^{2i\alpha_\lambda(x)}\,\mathrm{d}^dx=0$ and gives the kinetic energy
    
    $$
        E(\lambda) = T_W[n]+\frac{1}{2}\int_\mathbb{R}m(t)^3\left(\frac{\pi}{2}+2\pi\lambda\cos2\pi M(t)\right)^2\,\mathrm{d}t
    $$
    
    which is continuous, starts at the explicit construction $E(0)=T_W[n]+\frac{\pi^2}{8}\int_\mathbb{R}m(t)^3\,\mathrm{d}t$ and grows to $E(\lambda)\to\infty$ for $\lambda\to\infty$.

??? note "Proof"

    $$
        \begin{aligned}
            &\int_{\mathbb{R}^d}n(x)e^{2i\alpha_\lambda(x)}\,\mathrm{d}^dx &&\mid \text{substitution} \ \tau=M(x_1) \ \text{as in} \ \text{Explicit Construction} \\
            &= \int_0^2g(\tau)\,\mathrm{d}\tau &&\mid g(\tau)=e^{i\pi\tau+2i\lambda\sin2\pi\tau} \\
            &= \int_0^1g(\tau)+g(\tau+1)\,\mathrm{d}\tau &&\mid g(\tau+1)=e^{i\pi}g(\tau)=-g(\tau) \\
            &= 0
        \end{aligned}
    $$
    
    $\nabla\alpha_\lambda(x)=\left(\frac{\pi}{2}+2\pi\lambda\cos2\pi M(x_1)\right)m(x_1)e_1$ is bounded ([Upper bound](#upper-bound)), so the [Elements](#elements) apply and $\int_{\mathbb{R}^{d-1}}n(t, y)\,\mathrm{d}^{d-1}y=m(t)$ gives $E(\lambda)$. $E$ is a quadratic polynomial in $\lambda$ with leading coefficient $2\pi^2\int_\mathbb{R}m(t)^3\cos^22\pi M(t)\,\mathrm{d}t>0$.

## Sets

!!! tip "Result"

    $$
        \begin{aligned}
            \mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp &= \{\infty\} & T_W[n]&=\infty \\
            \mathcal{T}(\mathbb{R}^d, \mathbb{C}, N)[n]_\perp &= \left[T(\mathbb{R}^d, \mathbb{C}, N)[n]_\perp, \infty\right] & T_W[n]&<\infty \\
            \mathcal{T}(\mathbb{R}^d, \mathbb{R}, 1)[n]_\perp &= \{T_W[n], \infty\} & T_W[n]&<\infty \\
            \mathcal{T}(\mathbb{R}^d, \mathbb{R}, 2)[n]_\perp &\supseteq \left\{T(\mathbb{R}^d, \mathbb{R}, 2)[n]_\perp\right\}\cup\left[T_W[n]+\frac{\pi^2}{8}\int_\mathbb{R}m(t)^3\,\mathrm{d}t, \infty\right] & T_W[n]&<\infty
        \end{aligned}
    $$
    
    with the minimum
    
    $$
        T_W[n]+\frac{N-1}{4}\lambda_1[n] \leq T(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp = \min\mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp \leq T_W[n]+\frac{\pi^2(N^2-1)}{6N^2}\int_\mathbb{R}m(t)^3\,\mathrm{d}t
    $$
    
    (all for $\|n\|_{L^1(\mathbb{R}^d, \mathbb{R}_0^+)}=N\in\mathbb{N}^+$, otherwise empty).

??? note "Proof"

    - $T_W[n]=\infty$: $\mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp\subseteq\mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)[n]\subseteq[T_W[n], \infty]=\{\infty\}$ ([Squiggly Relations - Restrictions](../squiggly_relations.md#restrictions), [Density - Kinetic Energy](../density/kinetic_energy.md#sets)) and it is not empty ([Explicit Construction](explicit_construction.md)).
    - $\mathcal{T}(\mathbb{R}^d, \mathbb{C}, N)[n]_\perp=\left[T(\mathbb{R}^d, \mathbb{C}, N)[n]_\perp, \infty\right]$
    
        - $\subseteq$: $T(\mathbb{R}^d, \mathbb{C}, N)[n]_\perp$ is the infimum.
        - $\supseteq$: Boost the [minimum](#minimum) $\Phi$. $\lambda\mapsto\braket{\hat{T}}_{e^{i\lambda x_1}\Phi}$ is continuous, starts at $T(\mathbb{R}^d, \mathbb{C}, N)[n]_\perp$ and grows to $\infty$, so it runs through all of $\left[T(\mathbb{R}^d, \mathbb{C}, N)[n]_\perp, \infty\right[$ ([Boosts](#boosts), intermediate value theorem). $\infty$ by flipping the minimum ([Jumps](#jumps)).
    
    - $\mathcal{T}(\mathbb{R}^d, \mathbb{R}, 1)[n]_\perp$: See [Single Particle Again](../single_particle_again.md#kinetic-energy) ($\|n\|_{L^1(\mathbb{R}^d, \mathbb{R}_0^+)}=1$), the $\infty$ also by [Jumps](#jumps).
    - $\mathcal{T}(\mathbb{R}^d, \mathbb{R}, 2)[n]_\perp$: The [minimum](#minimum), the [twisting](#twisting-two-real-particles) with the intermediate value theorem and $\infty$ by flipping the explicit construction ([Jumps](#jumps)).
    - Minimum: [Lower bound](#lower-bound), [Minimum](#minimum), [Upper bound](#upper-bound).

!!! question "Interval?"

    Is $\mathcal{T}(\mathbb{R}^d, \mathbb{R}, N)[n]_\perp=\left[T(\mathbb{R}^d, \mathbb{R}, N)[n]_\perp, \infty\right]$ for real $N\geq2$ too, i.e. is the gap between the minimum and the explicit construction filled?
    
    For complex wavefunctions the boost did it. Real ones would need a continuous path of ensembles from the minimum up, which is the question whether the space of [closed curves](closed_curves.md) with finite bending energy is connected. [Centrally symmetric curves](closed_curves.md#centrally-symmetric-curves) already narrow the gap.
