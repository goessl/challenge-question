# Explicit Construction

For every density $n$ with $\|n\|_{L^1(\mathbb{R}^d, \mathbb{R}_0^+)}=N$ an ensemble $\Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp$ can always be written down explicitly!

## Two particles

For two real particles in one dimension ($\int_\mathbb{R}n(x)\,\mathrm{d}x=2$):

!!! tip "Construction"

    $$
        \begin{aligned}
            \phi_1(x) &= \sqrt{n(x)}\cos\alpha(x) & \alpha(x) &= \frac{\pi}{2}s(x) \\
            \phi_2(x) &= \sqrt{n(x)}\sin\alpha(x) & s(x) &= \int_{-\infty}^xn(y)\,\mathrm{d}y
        \end{aligned}
    $$

with kinetic energy (form from [Kinetic Energy - Elements](kinetic_energy.md#elements))

$$
    \begin{aligned}
        &\braket{\hat{T}}_\Phi \\
        &= T_W[n]+\frac{1}{2}\int_\mathbb{R}n(x)\alpha'(x)^2\,\mathrm{d}x &&\mid \alpha'=\frac{\pi}{2}s'=\frac{\pi}{2}n \\
        &= T_W[n]+\frac{1}{2}\int_\mathbb{R}n(x)\left(\frac{\pi}{2}n(x)\right)^2\,\mathrm{d}x \\
        &= T_W[n]+\frac{\pi^2}{8}\int_\mathbb{R}n(x)^3\,\mathrm{d}x
    \end{aligned}
$$

!!! tip "Upper bound"

    This always gives an upper bound to the minimal kinetic energy, constructively!
    
    $$
        T(\mathbb{R}, \mathbb{R}, 2)[n]_\perp \leq T_W[n]+\frac{\pi^2}{8}\int_\mathbb{R}n(x)^3\,\mathrm{d}x
    $$

!!! question "Improving"

    Can this bound be iteratively lowered until it reaches the minimal kinetic energy?
    Like adding some higher orders?
    
    A first improvement is in [Closed Curves - Centrally symmetric curves](closed_curves.md#centrally-symmetric-curves), the minimum itself is characterised in [Schrödinger](../schroedinger/preimage.md#euler-lagrange).

??? note "Proof"

    In [Preimage](preimage.md#solution) it was shown that the wavefunctions must have the structure
    
    $$
        \begin{aligned}
            \phi_1(x) &= \sqrt{n(x)}\cos\alpha(x) \\
            \phi_2(x) &= \sqrt{n(x)}\sin\alpha(x)
        \end{aligned} \qquad \alpha:\mathbb{R}\to\mathbb{R} \ \text{measurable}, \ \int_\mathbb{R}n(x)e^{2i\alpha(x)}\,\mathrm{d}x=0
    $$
    
    Only the condition for $\alpha$ is left to be checked:
    
    $$
        \begin{aligned}
            &\int_\mathbb{R}n(x)e^{2i\alpha(x)}\,\mathrm{d}x &&\mid \alpha=\frac{\pi}{2}s \\
            &= \int_\mathbb{R}n(x)e^{i\pi s(x)}\,\mathrm{d}x &&\mid \tau\overset{!}{=}s(x), \ \frac{\mathrm{d}\tau}{\mathrm{d}x}=s'(x)=n(x), \ s(-\infty)=0, \ s(+\infty)=2 \\
            &= \int_0^2e^{i\pi\tau}\,\mathrm{d}\tau &&\mid \int e^{a\tau}\,\mathrm{d}\tau=\frac{e^{a\tau}}{a}+C \\
            &= \left.\frac{-i}{\pi}e^{i\pi\tau}\right|_0^2 \\
            &= \frac{-i}{\pi}\left[e^{2\pi i}-e^0\right] &&\mid e^{2\pi i}=e^0=1 \\
            &= 0
        \end{aligned}
    $$
    
    The kinetic energy formula holds, because $\alpha$ is differentiable with bounded derivative $\alpha'=\frac{\pi}{2}n$ if $T_W[n]<\infty$ ([Kinetic Energy - Upper bound](kinetic_energy.md#upper-bound)). For $T_W[n]=\infty$ both sides are $\infty$ ([Density - Kinetic Energy](../density/kinetic_energy.md#sets)).

??? note "Explicit check of all conditions"

    Density
    
    $$
        \begin{aligned}
            &\phi_1(x)^2+\phi_2(x)^2 \\
            &= \left(\sqrt{n(x)}\cos\alpha(x)\right)^2+\left(\sqrt{n(x)}\sin\alpha(x)\right)^2 \\
            &= n(x)\cos^2\alpha(x) + n(x)\sin^2\alpha(x) \\
            &= n(x)\left(\cos^2\alpha(x)+\sin^2\alpha(x)\right) &&\mid \cos^2y+\sin^2y=1 \\
            &= n(x)
        \end{aligned}
    $$
    
    Normalisation of $\phi_1$
    
    $$
        \begin{aligned}
            &\int_\mathbb{R}\phi_1(x)^2\,\mathrm{d}x \\
            &= \int_\mathbb{R}\left(\sqrt{n(x)}\cos\alpha(x)\right)^2\,\mathrm{d}x \\
            &= \int_\mathbb{R}n(x)\cos^2\frac{\pi}{2}s(x)\,\mathrm{d}x &&\mid \cos^2y=\frac{1+\cos2y}{2} \\
            &= \int_\mathbb{R}n(x)\frac{1+\cos\pi s(x)}{2}\,\mathrm{d}x \\
            &= \frac{1}{2}\int_\mathbb{R}n(x)\,\mathrm{d}x+\frac{1}{2}\int_\mathbb{R}n(x)\cos\pi s(x)\,\mathrm{d}x &&\mid\int_\mathbb{R}n(x)\,\mathrm{d}x=2 \\
            &= 1+\frac{1}{2}\int_\mathbb{R}n(x)\cos\pi s(x)\,\mathrm{d}x &&\mid \tau\overset{!}{=}s(x), \ \frac{\mathrm{d}\tau}{\mathrm{d}x}=n(x), \ s(-\infty)=0, \ s(+\infty)=2 \\
            &= 1+\frac{1}{2}\int_0^2\cos\pi\tau\,\mathrm{d}\tau &&\mid \int\cos\pi\tau\,\mathrm{d}\tau=\frac{\sin\pi\tau}{\pi}+C \\
            &= 1+\left.\frac{\sin\pi\tau}{2\pi}\right|_0^2 \\
            &= 1+\frac{1}{2\pi}\left[\sin2\pi-\sin0\right] &&\mid \sin2\pi=\sin0=0 \\
            &= 1
        \end{aligned}
    $$
    
    Normalisation of $\phi_2$
    
    $$
        \begin{aligned}
            &\int_\mathbb{R}\phi_2(x)^2\,\mathrm{d}x \\
            &= \int_\mathbb{R}\left(\sqrt{n(x)}\sin\alpha(x)\right)^2\,\mathrm{d}x \\
            &= \int_\mathbb{R}n(x)\sin^2\frac{\pi}{2}s(x)\,\mathrm{d}x &&\mid \sin^2y=\frac{1-\cos2y}{2} \\
            &= \int_\mathbb{R}n(x)\frac{1-\cos\pi s(x)}{2}\,\mathrm{d}x \\
            &= \frac{1}{2}\int_\mathbb{R}n(x)\,\mathrm{d}x-\frac{1}{2}\int_\mathbb{R}n(x)\cos\pi s(x)\,\mathrm{d}x &&\mid\int_\mathbb{R}n(x)\,\mathrm{d}x=2 \\
            &= 1-\frac{1}{2}\int_\mathbb{R}n(x)\cos\pi s(x)\,\mathrm{d}x &&\mid \tau\overset{!}{=}s(x), \ \frac{\mathrm{d}\tau}{\mathrm{d}x}=n(x), \ s(-\infty)=0, \ s(+\infty)=2 \\
            &= 1-\frac{1}{2}\int_0^2\cos\pi\tau\,\mathrm{d}\tau &&\mid \int\cos\pi\tau\,\mathrm{d}\tau=\frac{\sin\pi\tau}{\pi}+C \\
            &= 1-\left.\frac{\sin\pi\tau}{2\pi}\right|_0^2 \\
            &= 1-\frac{1}{2\pi}\left[\sin2\pi-\sin0\right] &&\mid \sin2\pi=\sin0=0 \\
            &= 1
        \end{aligned}
    $$
    
    Orthogonality
    
    $$
        \begin{aligned}
            &\int_\mathbb{R}\phi_1(x)\phi_2(x)\,\mathrm{d}x \\
            &= \int_\mathbb{R}\sqrt{n(x)}\cos\frac{\pi}{2}s(x)\sqrt{n(x)}\sin\frac{\pi}{2}s(x)\,\mathrm{d}x \\
            &= \int_\mathbb{R}n(x)\cos\frac{\pi}{2}s(x)\sin\frac{\pi}{2}s(x)\,\mathrm{d}x &&\mid \cos y\sin y=\frac{\sin2y}{2} \\
            &= \frac{1}{2}\int_\mathbb{R}n(x)\sin\pi s(x)\,\mathrm{d}x &&\mid \tau\overset{!}{=}s(x), \ \frac{\mathrm{d}\tau}{\mathrm{d}x}=n(x), \ s(-\infty)=0, \ s(+\infty)=2 \\
            &= \frac{1}{2}\int_0^2\sin\pi\tau\,\mathrm{d}\tau &&\mid \int\sin\pi\tau\,\mathrm{d}\tau=-\frac{\cos\pi\tau}{\pi}+C \\
            &= -\left.\frac{\cos\pi\tau}{2\pi}\right|_0^2 \\
            &= -\frac{1}{2\pi}\left[\cos2\pi-\cos0\right] &&\mid \cos2\pi=\cos0=1 \\
            &= 0
        \end{aligned}
    $$

## Any number of particles, any dimension

The same trick works along the first axis. Let

$$
    m(t) = \int_{\mathbb{R}^{d-1}}n(t, y)\,\mathrm{d}^{d-1}y \qquad M(t) = \int_{-\infty}^tm(\tau)\,\mathrm{d}\tau \qquad F(x) = \frac{M(x_1)}{N}
$$

be the marginal density along $x_1$, its cumulative distribution and the normalised cumulative distribution $F:\mathbb{R}^d\to[0, 1]$. For $d=1$ simply $m=n$ and $M=s$.

!!! tip "Construction"

    $$
        \begin{aligned}
            \left\{\sqrt{\frac{n}{N}}e^{i\omega_kF}\right\}_{k=1}^N &\in \mathbf{\Phi}(\mathbb{R}^d, \mathbb{C}, N)[n]_\perp \\
            \left\{\sqrt{\frac{2n}{N}}\cos\omega_kF, \sqrt{\frac{2n}{N}}\sin\omega_kF\right\}_{k:\,\omega_k>0}\cup\begin{cases}
                \left\{\sqrt{\frac{n}{N}}\right\} & N \ \text{odd} \\
                \{\} & N \ \text{even}
            \end{cases} &\in \mathbf{\Phi}(\mathbb{R}^d, \mathbb{R}, N)[n]_\perp
        \end{aligned} \qquad \omega_k=(2k-N-1)\pi
    $$
    
    both with kinetic energy
    
    $$
        T_W[n]+\frac{\pi^2(N^2-1)}{6N^2}\int_\mathbb{R}m(t)^3\,\mathrm{d}t
    $$
    
    For $d=1$, $N=2$ the real ensemble is exactly the [two particle construction](#two-particles) ($\omega_2=\pi$, $F=\frac{s}{2}$).

So the frequencies $\omega_k$ are spread symmetrically around zero, $\pm(N-1)\pi, \pm(N-3)\pi, \dots$, and the real ensemble just pairs up $\pm\omega_k$ into a cosine and a sine.

Up to a common phase these are the *equidensity orbitals* of [Harriman (1981)](https://doi.org/10.1103/PhysRevA.24.680).

??? note "Proof"

    Substitution along the first axis: for any bounded $f:[0, 1]\to\mathbb{C}$
    
    $$
        \begin{aligned}
            &\int_{\mathbb{R}^d}n(x)f(F(x))\,\mathrm{d}^dx &&\mid F(x)=\frac{M(x_1)}{N} \ \text{only depends on} \ x_1 \\
            &= \int_\mathbb{R}\int_{\mathbb{R}^{d-1}}n(t, y)\,\mathrm{d}^{d-1}y\,f\left(\frac{M(t)}{N}\right)\,\mathrm{d}t &&\mid m(t)=\int_{\mathbb{R}^{d-1}}n(t, y)\,\mathrm{d}^{d-1}y \\
            &= \int_\mathbb{R}m(t)f\left(\frac{M(t)}{N}\right)\,\mathrm{d}t &&\mid \tau\overset{!}{=}\frac{M(t)}{N}, \ \frac{\mathrm{d}\tau}{\mathrm{d}t}=\frac{m(t)}{N}, \ M(-\infty)=0, \ M(+\infty)=N \\
            &= N\int_0^1f(\tau)\,\mathrm{d}\tau
        \end{aligned}
    $$
    
    - Density: $\sum_{k=1}^N\left|\sqrt{\frac{n}{N}}e^{i\omega_kF}\right|^2=\sum_{k=1}^N\frac{n}{N}=n$
    - Orthonormality:
    
        $$
            \begin{aligned}
                &\Braket{\sqrt{\frac{n}{N}}e^{i\omega_kF}|\sqrt{\frac{n}{N}}e^{i\omega_lF}}_{L^2(\mathbb{R}^d, \mathbb{C})} \\
                &= \frac{1}{N}\int_{\mathbb{R}^d}n(x)e^{i(\omega_l-\omega_k)F(x)}\,\mathrm{d}^dx &&\mid \text{substitution above} \\
                &= \int_0^1e^{i(\omega_l-\omega_k)\tau}\,\mathrm{d}\tau &&\mid \omega_l-\omega_k=2\pi(l-k) \\
                &= \int_0^1e^{2\pi i(l-k)\tau}\,\mathrm{d}\tau \\
                &= \delta_{kl}
            \end{aligned}
        $$
    
    - Kinetic energy: with $u_k=\frac{e^{i\omega_kF}}{\sqrt{N}}$ in the form of [Kinetic Energy - Elements](kinetic_energy.md#elements)
    
        $$
            \begin{aligned}
                &\braket{\hat{T}}_\Phi \\
                &= T_W[n]+\frac{1}{2}\int_{\mathbb{R}^d}n(x)\sum_{k=1}^N\|\nabla u_k(x)\|_2^2\,\mathrm{d}^dx &&\mid \nabla u_k=i\omega_ku_k\nabla F, \ |u_k|^2=\frac{1}{N}, \ \nabla F(x)=\frac{m(x_1)}{N}e_1 \\
                &= T_W[n]+\frac{1}{2}\int_{\mathbb{R}^d}n(x)\frac{m(x_1)^2}{N^3}\sum_{k=1}^N\omega_k^2\,\mathrm{d}^dx &&\mid \sum_{k=1}^N(2k-N-1)^2=\frac{N(N^2-1)}{3} \\
                &= T_W[n]+\frac{\pi^2(N^2-1)}{6N^2}\int_{\mathbb{R}^d}n(x)m(x_1)^2\,\mathrm{d}^dx &&\mid \int_{\mathbb{R}^{d-1}}n(t, y)\,\mathrm{d}^{d-1}y=m(t) \\
                &= T_W[n]+\frac{\pi^2(N^2-1)}{6N^2}\int_\mathbb{R}m(t)^3\,\mathrm{d}t
            \end{aligned}
        $$
        
        The formula holds as $u$ is differentiable with bounded derivative if $T_W[n]<\infty$ ([Kinetic Energy - Upper bound](kinetic_energy.md#upper-bound)), otherwise both sides are $\infty$.
    
    - Real ensemble: $\omega_{N+1-k}=-\omega_k$, so each pair $\pm\omega_k$ of the complex ensemble is turned into the real pair by the constant unitary
    
        $$
            \begin{pmatrix}
                \sqrt{\frac{2n}{N}}\cos\omega_kF \\
                \sqrt{\frac{2n}{N}}\sin\omega_kF
            \end{pmatrix} = \frac{1}{\sqrt{2}}\begin{pmatrix}
                1 & 1 \\
                -i & i
            \end{pmatrix}\begin{pmatrix}
                \sqrt{\frac{n}{N}}e^{+i\omega_kF} \\
                \sqrt{\frac{n}{N}}e^{-i\omega_kF}
            \end{pmatrix}
        $$
        
        and the middle $\omega_{\frac{N+1}{2}}=0$ ($N$ odd) is already real. Constant unitaries keep density, orthonormality and kinetic energy ([Preimage - Rotations](preimage.md#rotations)).

Together with [Squiggly Relations - Density & orthonormality](../squiggly_relations.md#density-orthonormality):

!!! tip "Non-emptiness"

    $$
        \mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp\neq\{\} \qquad \Leftrightarrow \qquad \|n\|_{L^1(\mathbb{R}^d, \mathbb{R}_0^+)}=N
    $$
