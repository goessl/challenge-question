# Non-uniqueness

*Constructiveness is followed by destructiveness.*

It is quickly shown that in general there may be multiple ensembles $\Phi=\{\phi_1, \phi_2\}$ and $\Psi=\{\psi_1, \psi_2\}$ in $\mathbf{\Phi}(\mathbb{R}, \mathbb{R}, 2)[n]_\perp$ with the same density $n$ and different kinetic energies $\braket{\hat{T}}_\Phi\neq\braket{\hat{T}}_\Psi$.

## First ensemble

The natural choice for the first ensemble $\Phi$ are the [Hermite functions](https://en.wikipedia.org/wiki/Hermite_polynomials#Hermite_functions)

$$
    \begin{aligned}
        \phi_1(x) &= h_0(x) = \frac{e^{-\frac{x^2}{2}}}{\sqrt{\sqrt{\pi}}} \\
        \phi_2(x) &= h_1(x) = \sqrt{\frac{2}{\sqrt{\pi}}}e^{-\frac{x^2}{2}}x
    \end{aligned}
$$

with their density

$$
    \begin{aligned}
        &n(x) \\
        &= \phi_1(x)^2 + \phi_2(x)^2 \\
        &= \frac{e^{-x^2}}{\sqrt{\pi}} + \frac{2e^{-x^2}x^2}{\sqrt{\pi}} \\
        &= \frac{e^{-x^2}}{\sqrt{\pi}}\left(2x^2+1\right)
    \end{aligned}
$$

and their kinetic energy

$$
    \begin{aligned}
        &\braket{\hat{T}}_\Phi \\
        &= \frac{1}{2}\int_\mathbb{R}\phi_1'(x)^2+\phi_2'(x)^2\,\mathrm{d}x \\
        &= \frac{1}{2}\int_\mathbb{R}\left(-\frac{e^{-\frac{x^2}{2}}x}{\sqrt{\sqrt{\pi}}}\right)^2+\left(-\sqrt{\frac{2}{\sqrt{\pi}}}e^{-\frac{x^2}{2}}(x^2-1)\right)^2\,\mathrm{d}x \\
        &= \frac{1}{2}\int_\mathbb{R}\frac{e^{-x^2}x^2}{\sqrt{\pi}}+\frac{2e^{-x^2}}{\sqrt{\pi}}(x^4-2x^2+1)\,\mathrm{d}x \\
        &= \frac{1}{2\sqrt{\pi}}\int_\mathbb{R}e^{-x^2}(2x^4-3x^2+2)\,\mathrm{d}x &&\mid \int_\mathbb{R}e^{-x^2}x^{2j}\,\mathrm{d}x=\sqrt{\pi}\frac{(2j-1)!!}{2^j} \\
        &= \frac{1}{2\sqrt{\pi}}\sqrt{\pi}\left(2\frac{3}{4}-3\frac{1}{2}+2\right) \\
        &= 1
    \end{aligned}
$$

which is the well known $\braket{\hat{T}}_{h_0}+\braket{\hat{T}}_{h_1}=\frac{1}{4}+\frac{3}{4}$.

In the form of [Preimage](preimage.md#solution) the angle is $\tan\alpha=\frac{\phi_2}{\phi_1}=\sqrt{2}x$:

$$
    \alpha(x) = \arctan\sqrt{2}x \qquad \alpha'(x) = \frac{\sqrt{2}}{1+2x^2}
$$

so the kinetic energy splits ([Kinetic Energy - Elements](kinetic_energy.md#elements)) into

$$
    \begin{aligned}
        &\frac{1}{2}\int_\mathbb{R}n(x)\alpha'(x)^2\,\mathrm{d}x \\
        &= \frac{1}{2}\int_\mathbb{R}\frac{e^{-x^2}}{\sqrt{\pi}}\left(2x^2+1\right)\frac{2}{\left(1+2x^2\right)^2}\,\mathrm{d}x \\
        &= \frac{1}{\sqrt{\pi}}\int_\mathbb{R}\frac{e^{-x^2}}{2x^2+1}\,\mathrm{d}x &&\mid \int_\mathbb{R}\frac{e^{-x^2}}{2x^2+1}\,\mathrm{d}x=\sqrt{\frac{e}{2}}\pi\text{erfc}\frac{1}{\sqrt{2}} \\
        &= \sqrt{\frac{e\pi}{2}}\text{erfc}\frac{1}{\sqrt{2}} \\
        &= 0.655\dots \\
        \\
        &T_W[n] \\
        &= \braket{\hat{T}}_\Phi-\frac{1}{2}\int_\mathbb{R}n(x)\alpha'(x)^2\,\mathrm{d}x \\
        &= 1-\sqrt{\frac{e\pi}{2}}\text{erfc}\frac{1}{\sqrt{2}} \\
        &= 0.344\dots
    \end{aligned}
$$

## Second ensemble

Now an ensemble $\Psi$ with the same density is constructed as described in [Explicit Construction](explicit_construction.md#two-particles):

$$
    \begin{aligned}
        s(x) &= \int_{-\infty}^xn(y)\,\mathrm{d}y \\
        &= \int_{-\infty}^x\frac{e^{-y^2}}{\sqrt{\pi}}\left(2y^2+1\right)\,\mathrm{d}y \\
        &= \text{erf}(x)+1-\frac{e^{-x^2}x}{\sqrt{\pi}} \\
        \alpha(x) &= \frac{\pi}{2}s(x) \\
        &= \frac{\pi}{2}(\text{erf}(x)+1)-\frac{\sqrt{\pi}}{2}e^{-x^2}x \\
        \psi_1(x) &= \sqrt{n(x)}\cos\alpha(x) \\
        &= \frac{e^{-\frac{x^2}{2}}}{\sqrt{\sqrt{\pi}}}\sqrt{2x^2+1}\cos\left(\frac{\pi}{2}(\text{erf}(x)+1)-\frac{\sqrt{\pi}}{2}e^{-x^2}x\right) \\
        \psi_2(x) &= \sqrt{n(x)}\sin\alpha(x) \\
        &= \frac{e^{-\frac{x^2}{2}}}{\sqrt{\sqrt{\pi}}}\sqrt{2x^2+1}\sin\left(\frac{\pi}{2}(\text{erf}(x)+1)-\frac{\sqrt{\pi}}{2}e^{-x^2}x\right)
    \end{aligned}
$$

With $T_W[n]$ from the first ensemble only $\int_\mathbb{R}n^3$ is left for its kinetic energy:

$$
    \begin{aligned}
        &\braket{\hat{T}}_\Psi \\
        &= T_W[n]+\frac{\pi^2}{8}\int_\mathbb{R}n(x)^3\,\mathrm{d}x \\
        &= T_W[n]+\frac{\pi^2}{8}\int_\mathbb{R}\frac{e^{-3x^2}}{\sqrt{\pi}^3}\left(2x^2+1\right)^3\,\mathrm{d}x &&\mid \left(2x^2+1\right)^3=8x^6+12x^4+6x^2+1 \\
        &= T_W[n]+\frac{\sqrt{\pi}}{8}\int_\mathbb{R}e^{-3x^2}\left(8x^6+12x^4+6x^2+1\right)\,\mathrm{d}x &&\mid \int_\mathbb{R}e^{-ax^2}x^{2j}\,\mathrm{d}x=\sqrt{\frac{\pi}{a}}\frac{(2j-1)!!}{(2a)^j} \\
        &= T_W[n]+\frac{\sqrt{\pi}}{8}\sqrt{\frac{\pi}{3}}\left(8\frac{15}{216}+12\frac{3}{36}+6\frac{1}{6}+1\right) \\
        &= T_W[n]+\frac{\pi}{8\sqrt{3}}\frac{32}{9} \\
        &= 1-\sqrt{\frac{e\pi}{2}}\text{erfc}\frac{1}{\sqrt{2}}+\frac{4\pi}{9\sqrt{3}} \\
        &= 1.150\dots \neq \braket{\hat{T}}_\Phi=1
    \end{aligned}
$$

## Discussion

This shows that in general $\mathbf{\Phi}(\mathbb{R}, \mathbb{R}, 2)[n]_\perp$ & $\mathcal{T}(\mathbb{R}, \mathbb{R}, 2)[n]_\perp$ contain more than one element. In fact, [Kinetic Energy](kinetic_energy.md#sets) shows that there are always infinitely many.

For this density the bounds of [Kinetic Energy](kinetic_energy.md) read ($\lambda_1[n]=0.911\dots$ numerically)

$$
    \underbrace{T_W[n]+\frac{\pi^2}{16}\lambda_1[n]}_{0.906\dots} \leq T(\mathbb{R}, \mathbb{R}, 2)[n]_\perp \leq \underbrace{\braket{\hat{T}}_\Phi}_{1} \leq \underbrace{\braket{\hat{T}}_\Psi}_{1.150\dots}
$$

and the Hermite ensemble is actually the minimum, $T(\mathbb{R}, \mathbb{R}, 2)[n]_\perp=1$, because it is the ground state of the harmonic oscillator ([Ground State](../schroedinger/ground_state.md#examples)).

![orthonormal_non_uniqueness](non_uniqueness.png)

[numerical verification & plot](non_uniqueness.py)
