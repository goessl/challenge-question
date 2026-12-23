# Single Particle Again

$$
    N = 1
$$

## Preimage

From [Single Particle](../single_particle.md) formally now

!!! tip "Ensembles"

    $$
        \begin{aligned}
            \mathbf{\Phi}(\mathbb{R}^d, \mathbb{C}, 1)[n] &= \left\{\left\{e^{i\theta}\sqrt{n}\right\} \mid \theta:\mathbb{R}^d\to\mathbb{R} \ \text{measurable}\right\} \\
            \mathbf{\Phi}(\mathbb{R}^d, \mathbb{R}, 1)[n] &= \left\{\left\{e^{i\theta}\sqrt{n}\right\} \mid \theta:\mathbb{R}^d\to\{0, \pi\} \ \text{measurable}\right\} \\
            &= \left\{\left\{\sigma\sqrt{n}\right\} \mid \sigma:\mathbb{R}^d\to\{\pm1\} \ \text{measurable}\right\}
        \end{aligned}
    $$
    
    further restricted
    
    $$
        \begin{aligned}
            \mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, 1)[n]_\perp &= \begin{cases}
                \mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, 1)[n] & \|n\|_{L^1(\mathbb{R}^d, \mathbb{R}_0^+)}=1 \\
                \{\} & \|n\|_{L^1(\mathbb{R}^d, \mathbb{R}_0^+)}\neq1
            \end{cases}
        \end{aligned}
    $$

??? note "Proof"

    $$
        \begin{aligned}
            \mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, 1)[n] &= \left\{\Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, 1) \mid P[n](\Phi)\right\} &&\mid P[n](\Phi) \ \Leftrightarrow \ D(\Phi)=n \\
            &= \left\{\Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, 1) \mid D(\Phi)=n\right\} &&\mid D(\Phi)=\sum_{\phi\in\Phi}|\phi|^2 \\
            &= \left\{\Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, 1) \mid \sum_{\phi\in\Phi}|\phi|^2=n\right\} &&\mid \Phi=\{\phi\} \\
            &= \left\{\Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, 1) \mid |\phi|^2=n\right\} \\
            &\qquad\mid |\phi|^2=n \ \Leftrightarrow \ \phi=e^{i\theta}\sqrt{n} \quad \theta:\mathbb{R}^d\to\begin{cases}
                \mathbb{R} & \mathbb{K}=\mathbb{C} \\
                \{0, \pi\} & \mathbb{K}=\mathbb{R}
            \end{cases} \\
            &= \left\{\{e^{i\theta}\sqrt{n}\} \mid \theta:\mathbb{R}^d\to\begin{cases}
                \mathbb{R} & \mathbb{K}=\mathbb{C} \\
                \{0, \pi\} & \mathbb{K}=\mathbb{R}
            \end{cases}\right\}
        \end{aligned}
    $$

## Kinetic energy

For the future define

!!! tip "von Weizsäcker energy"

    $$
        \begin{aligned}
            T_W[n] &= \frac{1}{8}\int_{\mathbb{R}^d}\frac{\|\nabla n(x)\|_2^2}{n(x)}\,\mathrm{d}^dx \\
            &= \frac{1}{2}\int_{\mathbb{R}^d}\left\|\nabla\sqrt{n(x)}\right\|_2^2\,\mathrm{d}^dx \\
            &= \frac{1}{2}\int_{\mathbb{R}^d}\|k\mathcal{F}[\sqrt{n}](k)\|_2^2\,\mathrm{d}^dk \in[0,\infty]
        \end{aligned}
    $$

because then from [Single Particle](../single_particle.md)

$$
    \begin{aligned}
        \braket{\hat{T}}_\Phi &= \braket{\hat{T}}_{\{\phi\}} = \braket{\hat{T}}_\phi \\
        &= \frac{1}{8}\int_{\mathbb{R}^d}\frac{\|\nabla n(x)\|_2^2}{n(x)}+4n(x)\|\nabla\theta(x)\|_2^2\,\mathrm{d}^dx &&\mid \frac{1}{8}\int_{\mathbb{R}^d}\frac{\|\nabla n(x)\|_2^2}{n(x)}\,\mathrm{d}^dx=T_W[n] \\
        &= T_W[n]+\frac{1}{2}\int_{\mathbb{R}^d}n(x)\|\nabla\theta(x)\|_2^2\,\mathrm{d}^dx
    \end{aligned}
$$

and

!!! tip "Kinetic energy"

    $$
        \begin{aligned}
            \mathcal{T}(\mathbb{R}^d, \mathbb{C}, 1)[n] &= \begin{cases}
                [T_W[n], \infty] & n\neq0 \\
                \{0\} & n=0
            \end{cases} \\
            \mathcal{T}(\mathbb{R}^d, \mathbb{R}, 1)[n] &= \begin{cases}
                \{T_W[n], \infty\} & n\neq0 \\
                \{0\} & n=0
            \end{cases}
        \end{aligned}
    $$
    
    further restricted
    
    $$
        \begin{aligned}
            \mathcal{T}(\mathbb{R}^d, \mathbb{C}, 1)[n]_\perp &= \begin{cases}
                [T_W[n], \infty] & \|n\|_{L^1(\mathbb{R}^d, \mathbb{R}_0^+)}=1 \\
                \{\} & \|n\|_{L^1(\mathbb{R}^d, \mathbb{R}_0^+)}\neq1
            \end{cases} \\
            \mathcal{T}(\mathbb{R}^d, \mathbb{R}, 1)[n]_\perp &= \begin{cases}
                \{T_W[n], \infty\} & \|n\|_{L^1(\mathbb{R}^d, \mathbb{R}_0^+)}=1 \\
                \{\} & \|n\|_{L^1(\mathbb{R}^d, \mathbb{R}_0^+)}\neq1
            \end{cases}
        \end{aligned}
    $$
    
    and finally
    
    $$
        \begin{aligned}
            T(\mathbb{R}^d, \mathbb{K}, 1)[n] &= T_W[n] \\
            T(\mathbb{R}^d, \mathbb{K}, 1)[n]_\perp &= \begin{cases}
                T_W[n] & \|n\|_{L^1(\mathbb{R}^d, \mathbb{R}_0^+)}=1 \\
                \infty & \|n\|_{L^1(\mathbb{R}^d, \mathbb{R}_0^+)}\neq1
            \end{cases}
        \end{aligned}
    $$

??? note "Proof"

    TODO
    
    $\mathcal{T}(\mathbb{R}^d, \mathbb{K}, 1)[0]=\{0\}$ already known.
    
    For $n\neq0$
    
    - Complex
    
        - finite
        
            $$
                \begin{aligned}
                    \theta(x) &\overset{!}{=} \sqrt{2}cx \quad c\in\mathbb{R} \\
                    \braket{\hat{T}}_\Phi &= T_W[n]+\frac{1}{2}\int_\mathbb{R}n(x)\theta'(x)^2\,\mathrm{d}x \\
                    &= T_W[n]+\frac{1}{2}\int_\mathbb{R}n(x)2c^2\,\mathrm{d}x \\
                    &= T_W[n]+c^2\|n\|_{L^1(\mathbb{R}, \mathbb{R}_0^+)} \\
                    &\in \begin{cases}
                        [T_W[n], \infty[ & n\neq0 \\
                        \{T_W[n]\}=\{0\} & n=0
                    \end{cases}
                \end{aligned}
            $$
        
        - infinite
        
            TODO
            
            $$
                \begin{aligned}
                    F(x) &= \int_{-\infty}^xn(y)\,\mathrm{d}y \qquad  F:\mathbb{R}\to[0, \|n\|_{L^1(\mathbb{R},\mathbb{R}_0^+)}] \\
                    x_0 &\overset{!}{=} \inf\sup n \\
                    \alpha(x) &= \int_{-\infty}^x\begin{cases}
                        \frac{1}{\sqrt{F(y)}} & F(y)>0 \\
                        0 & F(y)=0
                    \end{cases}\,\mathrm{d}y = \begin{cases}
                        \int_{-\infty}^x\frac{1}{\sqrt{F(y)}}\,\mathrm{d}y & x\geq x_0 \\
                        0 & x\leq x_0
                    \end{cases} \\
                    \alpha'(x) &= \begin{cases}
                        \frac{1}{\sqrt{F(x)}} & F(x)>0 \\
                        0 & F(x)=0
                    \end{cases} = \begin{cases}
                        \frac{1}{\sqrt{F(x)}} & x\geq x_0 \\
                        0 & x\leq x_0
                    \end{cases} \\
                    \int_\mathbb{R}n(x)\alpha'(x)^2\,\mathrm{d}x &= \int_{x_0}^\infty\frac{n(x)}{F(x)}\,\mathrm{d}x \\
                    &= \ln F\mid_{x_0}^\infty \\
                    &= \ln F(\infty) - \ln F(x_0) \\
                    &= \|n\|_{L^1(\mathbb{R},\mathbb{R}_0^+)}+\infty \\
                    &= \infty
                \end{aligned}
            $$
        
    - Real
    
        TODO
        
        Only two possibilities:
        
        - no phase jump in "dense region" of $n$: $T_W$
        - phase jump in "dense region" of $n$: $\infty$

!!! warning "TODO: Schrödinger"

    $$
        \mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, 1)[n]^S \qquad \mathcal{T}(\mathbb{R}^d, \mathbb{K}, 1)[n]^S \qquad T(\mathbb{R}^d, \mathbb{K}, 1)[n]^S
    $$