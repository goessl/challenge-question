# Kinetic Energy

## Objective

Study the kinetic energy for the density restricted preimage

$$
    \mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)[n] = \left\{\braket{\hat{T}}_\Phi \mid \Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n]\right\}
$$

## Elements

Plugging in the form found in [Preimage](preimage.md)

$$
    \mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n] = \left\{\sqrt{n}\left\{u_k\right\}_{k=1}^N \mid u: \mathbb{R}^d\to S(\mathbb{K}^N) \ \text{measurable}\right\}
$$

gives

$$
    \begin{aligned}
        \braket{\hat{T}}_\Phi &= \frac{1}{2}\int_{\mathbb{R}^d}\sum_{\phi\in\Phi}\|\nabla\phi(x)\|_2^2\,\mathrm{d}^dx &&\mid \Phi=\left\{\sqrt{n}u_k\right\}_{k=1}^N \\
        &= \frac{1}{2}\int_{\mathbb{R}^d}\sum_{k=1}^N\left\|\nabla\sqrt{n(x)}u_k(x)\right\|_2^2\,\mathrm{d}^dx &&\mid \nabla(fg)=g\nabla f+f\nabla g \\
        &= \frac{1}{2}\int_{\mathbb{R}^d}\sum_{k=1}^N\left\|u_k(x)\nabla\sqrt{n(x)}+\sqrt{n(x)}\nabla u_k(x)\right\|_2^2\,\mathrm{d}^dx &&\mid \|a+b\|_2^2=\|a\|_2^2+2\Re\braket{a|b}_2+\|b\|_2^2 \\
        &= \frac{1}{2}\int_{\mathbb{R}^d}\sum_{k=1}^N\left(\left\|u_k(x)\nabla\sqrt{n(x)}\right\|_2^2+2\Re\Braket{u_k(x)\nabla\sqrt{n(x)}|\sqrt{n(x)}\nabla u_k(x)}_2+\left\|\sqrt{n(x)}\nabla u_k(x)\right\|_2^2\right)\,\mathrm{d}^dx &&\mid n(x)\in\mathbb{R}_0^+, \nabla\sqrt{n(x)}\in\mathbb{R}^d \\
        &= \frac{1}{2}\int_{\mathbb{R}^d}\left\|\nabla\sqrt{n(x)}\right\|_2^2\sum_{k=1}^N|u_k(x)|^2+2\sqrt{n(x)}\Braket{\nabla\sqrt{n(x)}|\sum_{k=1}^N\Re u_k(x)^*\nabla u_k(x)}_2+n(x)\sum_{k=1}^N\left\|\nabla u_k(x)\right\|_2^2\,\mathrm{d}^dx &&\mid \nabla|z|^2=\nabla z^*z=(\nabla z^*)z+z^*\nabla z=2\Re z^*\nabla z \\
        &= \frac{1}{2}\int_{\mathbb{R}^d}\left\|\nabla\sqrt{n(x)}\right\|_2^2\sum_{k=1}^N|u_k(x)|^2+\sqrt{n(x)}\Braket{\nabla\sqrt{n(x)}|\sum_{k=1}^N\nabla|u_k(x)|^2}_2+n(x)\sum_{k=1}^N\left\|\nabla u_k(x)\right\|_2^2\,\mathrm{d}^dx &&\mid \sum_k\nabla f_k=\nabla\sum_kf_k \\
        &= \frac{1}{2}\int_{\mathbb{R}^d}\left\|\nabla\sqrt{n(x)}\right\|_2^2\sum_{k=1}^N|u_k(x)|^2+\sqrt{n(x)}\Braket{\nabla\sqrt{n(x)}|\nabla\sum_{k=1}^N|u_k(x)|^2}_2+n(x)\sum_{k=1}^N\left\|\nabla u_k(x)\right\|_2^2\,\mathrm{d}^dx &&\mid \sum_{k=1}^N|u_k(x)|^2=\|u(x)\|_2^2=1 \\
        &= \frac{1}{2}\int_{\mathbb{R}^d}\left\|\nabla\sqrt{n(x)}\right\|_2^2+\sqrt{n(x)}\Braket{\nabla\sqrt{n(x)}|\nabla1}_2+n(x)\sum_{k=1}^N\left\|\nabla u_k(x)\right\|_2^2\,\mathrm{d}^dx &&\mid \nabla1=0 \\
        &= \frac{1}{2}\int_{\mathbb{R}^d}\left\|\nabla\sqrt{n(x)}\right\|_2^2+n(x)\sum_{k=1}^N\left\|\nabla u_k(x)\right\|_2^2\,\mathrm{d}^dx &&\mid \sum_{k=1}^N\left\|\nabla u_k\right\|_2^2=\|\nabla u^T\|_2^2 \\
        &= \frac{1}{2}\int_{\mathbb{R}^d}\left\|\nabla\sqrt{n(x)}\right\|_2^2+n(x)\|\nabla u^T(x)\|_2^2\,\mathrm{d}^dx
    \end{aligned}
$$

With the $\mathbf{\Phi}(\mathbb{R}, \mathbb{R}, 2)$ sub case, again as in [Single Particle Again](../single_particle_again.md):

$$
    \begin{aligned}
        u &= \begin{pmatrix}
            \cos\alpha \\
            \sin\alpha
        \end{pmatrix} \qquad \alpha:\mathbb{R}\to\mathbb{R} \\
        \Phi &= \sqrt{n}\begin{Bmatrix}
            \cos\alpha \\
            \sin\alpha
        \end{Bmatrix} \\
        \|\nabla u^T\|_2^2 &= \left\|\begin{pmatrix}
            \frac{\mathrm{d}}{\mathrm{d}x}
        \end{pmatrix}\begin{pmatrix}
            \cos\alpha & \sin\alpha
        \end{pmatrix}\right\|_2^2 \\
        &= \left\|\begin{pmatrix}
            -\alpha'\sin\alpha & \alpha'\cos\alpha
        \end{pmatrix}\right\|_2^2 \\
        &= (\alpha')^2\left\|\begin{pmatrix}
            -\sin\alpha & \cos\alpha
        \end{pmatrix}\right\|_2^2 &&\mid \left\|\begin{pmatrix}
            -\sin\alpha & \cos\alpha
        \end{pmatrix}\right\|_2^2=1 \\
        &= (\alpha')^2 \\
        \braket{\hat{T}}_\Phi &= T_W[n]+\frac{1}{2}\int_\mathbb{R}n(x)\|\nabla u^T(x)\|_2^2\,\mathrm{d}x \\
        &= T_W[n]+\frac{1}{2}\int_\mathbb{R}n(x)\alpha'(x)^2\,\mathrm{d}x
    \end{aligned}
$$

!!! question "von Weizsäcker"

    This looks like the [complex single particle](../../single_particle.md#solution) von Weizsäcker energy! There should be a duality $\mathbf{\Phi}(\mathbb{R}^d, \mathbb{C}, N)\cong\mathbf{\Phi}(\mathbb{R}^d, \mathbb{R}, 2N)$ by separating a single complex particle into real and imaginary part as separate wavefunction.

## Sets

!!! tip "Result"

    $$
        \begin{aligned}
            \mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)[n] &= \begin{cases}
                \{0\} & n=0 \\
                \{\} & n\neq0, \ N=0 \\
                \{T_W[n], \infty\} & n\neq0, \ N\dim_\mathbb{R}\mathbb{K}=1 \\
                [T_W[n], \infty] & n\neq0, \ N\dim_\mathbb{R}\mathbb{K}\geq2
            \end{cases} \\
            T(\mathbb{R}^d, \mathbb{K}, N)[n] &= \begin{cases}
                T_W[n] & n=0 \ \lor \ N\geq1 \\
                \infty & n\neq0, \ N=0
            \end{cases}
        \end{aligned}
    $$
    
    $N\dim_\mathbb{R}\mathbb{K}=1$ is the real single particle: $S(\mathbb{R}^1)=\{\pm1\}$ is the only disconnected unit sphere, so $u$ can only jump, not rotate.

??? note "Proof"

    $n=0$ already solved in [Squiggly Relations](../squiggly_relations.md#zero-density). For $n\neq0$:
    
    $$
        [T_W[n], \infty] \subseteq \mathcal{T}(\mathbb{R}^d, \mathbb{R}, N)[n] \subseteq \mathcal{T}(\mathbb{R}^d, \mathbb{C}, N)[n] \subseteq [T_W[n], \infty]
    $$
    
    - $[T_W[n], \infty] \subseteq \mathcal{T}(\mathbb{R}^d, \mathbb{R}, N)[n]$
    
        $$
            \begin{aligned}
                u &\overset{!}{=} \begin{pmatrix}
                    \cos\alpha(|x|) \\
                    \sin\alpha(|x|) \\
                    0 \\
                    \vdots
                \end{pmatrix} \\
                \Phi &= \sqrt{n}\begin{Bmatrix}
                    \cos\alpha(|x|) \\
                    \sin\alpha(|x|) \\
                    0 \\
                    \vdots
                \end{Bmatrix} \\
                \|\nabla u^T(x)\|_2^2 &= \left\|\nabla\begin{pmatrix}
                    \cos\alpha(|x|) & \sin\alpha(|x|) & 0 & \cdots
                \end{pmatrix}\right\|_2^2 \\
                &= \left\|\begin{pmatrix}
                    \nabla\cos\alpha(|x|) & \nabla\sin\alpha(|x|) & \nabla0 & \cdots
                \end{pmatrix}\right\|_2^2 &&\mid \nabla\alpha(|x|)=\alpha'(|x|)\nabla|x|=\alpha'(|x|)\frac{x}{|x|} \\
                &= \left\|\begin{pmatrix}
                    -\alpha'(|x|)\frac{x}{|x|}\sin\alpha(|x|) & \alpha'(|x|)\frac{x}{|x|}\cos\alpha(|x|) & 0 & \cdots
                \end{pmatrix}\right\|_2^2 \\
                &= \alpha'(|x|)^2\left\|\frac{x}{|x|}\begin{pmatrix}
                    -\sin\alpha(|x|) & \cos\alpha(|x|) & 0 & \cdots
                \end{pmatrix}\right\|_2^2 \\
                &\qquad\mid \|\vec{v}\vec{w}^\dagger\|_2^2=\braket{\vec{v}\vec{w}^\dagger|\vec{v}\vec{w}^\dagger}_2=\text{tr}\,\left(\vec{v}\vec{w}^\dagger\right)^\dagger\vec{v}\vec{w}^\dagger \\
                &\qquad\mid =\text{tr}\,\vec{w}\vec{v}^\dagger\vec{v}\vec{w}^\dagger\overset{|v|=1}{=}\text{tr}\,\vec{w}\vec{w}^\dagger=\vec{w}^\dagger\vec{w}\overset{|w|=1}{=}1 \\
                &= \alpha'(|x|)^2 \\
                \braket{\hat{T}}_\Phi &= T_W[n]+\frac{1}{2}\int_{\mathbb{R}^d}n(x)\|\nabla u^T(x)\|_2^2\,\mathrm{d}^dx \\
                &= T_W[n]+\frac{1}{2}\int_{\mathbb{R}^d}n(x)\alpha'(|x|)^2\,\mathrm{d}^dx
            \end{aligned}
        $$
        
        - $[T_W[n], \infty[ \subseteq \mathcal{T}(\mathbb{R}^d, \mathbb{R}, N)[n]$
        
            $$
                \begin{aligned}
                    \alpha(r) &\overset{!}{=} \sqrt{2}cr \qquad c\in\mathbb{R} \\
                    \braket{\hat{T}}_\Phi &= T_W[n]+\frac{1}{2}\int_{\mathbb{R}^d}n(x)\alpha'(\|x\|_2)^2\,\mathrm{d}^dx &&\mid \alpha'=\sqrt{2}c \\
                    &= T_W[n]+\frac{1}{2}\int_{\mathbb{R}^d}n(x)(\sqrt{2}c)^2\,\mathrm{d}^dx \\
                    &= T_W[n]+c^2\int_{\mathbb{R}^d}n(x)\,\mathrm{d}^dx \\
                    &= T_W[n]+c^2\|n\|_{L^1(\mathbb{R}^d, \mathbb{R}_0^+)} &&\mid \|n\|_{L^1(\mathbb{R}^d, \mathbb{R}_0^+)}\in\mathbb{R}^+ \\
                    &\in [T_W[n], \infty[
                \end{aligned}
            $$
    
    - $\mathcal{T}(\mathbb{R}^d, \mathbb{R}, N)[n] \subseteq \mathcal{T}(\mathbb{R}^d, \mathbb{C}, N)[n]$
    
        See [Squiggly Relations - Restrictions](../squiggly_relations.md#restrictions) & [Squiggly Relations - Ranges](../squiggly_relations.md#ranges).
    
    - $\mathcal{T}(\mathbb{R}^d, \mathbb{C}, N)[n] \subseteq [T_W[n], \infty]$
    
        $$
            \begin{aligned}
                \braket{\hat{T}}_\Phi &= T_W[n]+\frac{1}{2}\int_{\mathbb{R}^d}n(x)\|\nabla u(x)^T\|_2^2\,\mathrm{d}^dx \\
                &\qquad\mid n(x), \|\nabla u(x)^T\|_2^2\in[0,\infty] \\
                &\qquad\mid \frac{1}{2}\int_{\mathbb{R}^d}n(x)\|\nabla u(x)^T\|_2^2\,\mathrm{d}^dx\in[0,\infty] \\
                &\in [T_W[n], \infty] \\
                \\
                \mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)[n] &= \{\braket{\hat{T}}_\Phi \mid \Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n]\} \\
                &\qquad\mid \braket{\hat{T}}_\Phi\in[0,\infty] \\
                &\qquad\mid \{f(x)\mid x\in A\subseteq\text{dom}\,f\} \subseteq\text{ran}\,f \\
                &\subseteq [T_W[n], \infty]
            \end{aligned}
        $$
