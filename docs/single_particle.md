# Single Particle

## Objective

For a sole wavefunction $\phi:\mathbb{R}\to\mathbb{C}$, only the density $n=|\phi|^2$ is known. What is the kinetic energy?

## Approach

The wavefunction must necessarily have the form

$$
    n=|\phi|^2 \quad \Leftrightarrow \quad \phi=e^{i\theta}\sqrt{n} \qquad \theta:\mathbb{R}\to[0,2\pi[
$$

!!! warning "Discontinuous wavefunction"

    Physical wavefunctions usually have to be continuous. We assume $\sqrt{n}$ continuous. Then the arbitary phase $e^{i\theta}$ has to be continuous wherever $\sqrt{n(x)}\neq0$. This means for all real candidates sign changes can only occur on the nodes. Estimated, not mathematically rigorously checked. Doesn't matter. Shut up and integrate.

which is plugged into the kinetic energy formula:

$$
    \begin{aligned}
        \braket{\hat{T}} &= \frac{1}{2}\int_\mathbb{R}|\phi'(x)|^2\,\mathrm{d}x &&\mid \phi=e^{i\theta}\sqrt{n} \\
        &= \frac{1}{2}\int_\mathbb{R}\left|\frac{\mathrm{d}}{\mathrm{d}x}e^{i\theta(x)}\sqrt{n(x)}\right|^2\,\mathrm{d}x &&\mid \frac{\mathrm{d}}{\mathrm{d}x}e^{af(x)}=ae^{af(x)}f'(x), \ \frac{\mathrm{d}}{\mathrm{d}x}\sqrt{f(x)}=\frac{f'(x)}{2\sqrt{f(x)}} \\
        &= \frac{1}{2}\int_\mathbb{R}\left|ie^{i\theta(x)}\theta'(x)\sqrt{n(x)}+e^{i\theta(x)}\frac{n'(x)}{2\sqrt{n(x)}}\right|^2\,\mathrm{d}x &&\mid \left|e^{i\theta}\right|=1 \\
        &= \frac{1}{2}\int_\mathbb{R}\left|\frac{n'(x)}{2\sqrt{n(x)}}+i\theta'(x)\sqrt{n(x)}\right|^2\,\mathrm{d}x &&\mid |a+ib|^2=a^2+b^2 \\
        &= \frac{1}{2}\int_\mathbb{R}\frac{n'(x)^2}{4n(x)}+\theta'(x)^2n(x)\,\mathrm{d}x \\
        &= \frac{1}{8}\int_\mathbb{R}\frac{n'(x)^2}{n(x)}+4n(x)\theta'(x)^2\,\mathrm{d}x
    \end{aligned}
$$

## Solution

$$
    \braket{\hat{T}} = \frac{1}{8}\int_\mathbb{R}\frac{n'(x)^2}{n(x)}+4n(x)\theta'(x)^2\,\mathrm{d}x
$$

This solution is not unique. It leaves a phase freedom to the particle, always increasing its kinetic energy $T$ from the real solution $\text{ran}\,\phi\subseteq\mathbb{R} \ \Rightarrow \ \theta'=0$ as a sharp lower bound:

$$
    \braket{\hat{T}} = \frac{1}{8}\int_\mathbb{R}\frac{n'(x)^2}{n(x)}\,\mathrm{d}x = \frac{1}{2}\int_\mathbb{R}\left(\frac{\mathrm{d}}{\mathrm{d}x}\sqrt{n(x)}\right)^2\,\mathrm{d}x
$$

Observe that functional is unique despite that it has never been assumed that the particle is in the ground state, so it should work for all single particle densities.

!!! tip "von Weizsäcker"

    This is the [von Weizsäcker functional](https://en.wikipedia.org/wiki/Orbital-free_density_functional_theory#Von_Weizs%C3%A4cker_(vW)_kinetic_energy).
