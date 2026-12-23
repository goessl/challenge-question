# Mathematics & Quantum Mechanics Basics

## Functions

$$
    \begin{aligned}
        \mathcal{S}(\mathbb{R}^d, \mathbb{K}) &= \left\{f\in C^\infty(\mathbb{R}^d, \mathbb{K}) \mid \forall\alpha, \beta\in\mathbb{N}_0^d: \ \lim_{\|x\|_2\to\infty}x^\alpha D^\beta f(x)=0\right\} \\
        L^p(\mathbb{R}^d, \mathbb{K}) &= \left\{f:\mathbb{R}^d\to\mathbb{K} \mid \int_{\mathbb{R}^d}|f(x)|^p\,\mathrm{d}^dx<\infty \right\}
    \end{aligned}
$$

## Fourier transform

### Definition

$$
    \begin{aligned}
        \mathcal{F} &: L^1(\mathbb{R}^d, \mathbb{K})\to L^\infty(\mathbb{R}^d, \mathbb{C}) & \mathcal{F}[f] &= \frac{1}{\sqrt{2\pi}^d}\int_{\mathbb{R}^d}e^{-i\braket{x|\,\cdot\,}_2}f(x)\,\mathrm{d}^dx & f &\in L^1(\mathbb{R}^d, \mathbb{K}) \\
        \mathcal{F} &: L^2(\mathbb{R}^d, \mathbb{K})\to L^2(\mathbb{R}^d, \mathbb{C}) & \mathcal{F}[f] &= \lim_{R\to\infty}\mathcal{F}[f\,1_{[\pm R]^d}] & f &\in L^2(\mathbb{R}^d, \mathbb{K})
    \end{aligned}
$$

### Properties

$$
    \begin{aligned}
        \mathcal{F}[af+g] &= a\mathcal{F}[f]+\mathcal{F}[g] & \mathcal{F}\left[f\left(\frac{\,\cdot\,-y}{s}\right)\right] &= s^de^{-i\braket{y|\,\cdot\,}_2}\mathcal{F}[f](s\,\cdot\,) \quad s\in\mathbb{R}^+, \ y\in\mathbb{R}^d \\
        \braket{f|g}_{L^2(\mathbb{R}^d, \mathbb{K})} &= \braket{\mathcal{F}[f]|\mathcal{F}[g]}_{L^2(\mathbb{R}^d, \mathbb{C})} & \mathcal{F}\left[e^{-\frac{\|\,\cdot\,\|_2^2}{2}}\right] &= e^{-\frac{\|\,\cdot\,\|_2^2}{2}}
    \end{aligned}
$$

## Separable functions

### Definition

$$
    f=\prod_{j=0}^{d-1}f_j(\,\cdot\,_j) \qquad \begin{aligned}
        f &\in L^2(\mathbb{R}^d, \mathbb{K}) \\
        f_j &\in L^2(\mathbb{R}, \mathbb{K})
    \end{aligned}
$$

### Properties

$$
    \begin{aligned}
        \braket{f|g}_{L^2(\mathbb{R}^d, \mathbb{K})} &= \prod_{j=0}^{d-1}\braket{f_j|g_j}_{L^2(\mathbb{R}, \mathbb{K})} & \mathcal{F}[f] &= \prod_{j=0}^{d-1}\mathcal{F}[f_j](\,\cdot\,_j) \\
        \|f\|_{L^2(\mathbb{R}^d, \mathbb{K})}^2 &= \prod_{j=0}^{d-1}\|f_j\|_{L^2(\mathbb{R}, \mathbb{K})}^2 & \braket{\hat{T}}_f &= \sum_{j=0}^{d-1}\braket{\hat{T}}_{f_j}\prod_{l\neq j}\|f_l\|_{L^2(\mathbb{R}, \mathbb{K})}^2 \quad \text{where} \ \infty\cdot0=0
    \end{aligned}
$$

??? note "Proof"

    $$
        \begin{aligned}
            &\braket{f|g}_{L^2(\mathbb{R}^d, \mathbb{K})} &&\mid \braket{f|g}_{L^2(\mathbb{R}^d, \mathbb{K})}=\int_{\mathbb{R}^d}f^*(x)g(x)\,\mathrm{d}^dx \\
            &= \int_{\mathbb{R}^d}f^*(x)g(x)\,\mathrm{d}^dx &&\mid f^*(x)=\prod_jf_j^*(x_j), \ g(x)=\prod_lg_l(x_l) \\
            &= \int_{\mathbb{R}^d}\prod_jf_j^*(x_j)\prod_lg_l(x_l)\,\mathrm{d}^dx &&\mid \prod_jf_j^*(x_j)\prod_lg_l(x_l)=\prod_jf_j^*(x_j)g_j(x_j) \\
            &= \int_{\mathbb{R}^d}\prod_jf_j^*(x_j)g_j(x_j)\,\mathrm{d}^dx &&\mid \int_{\mathbb{R}^d}\prod_jf_j^*(x_j)g_j(x_j)\,\mathrm{d}^dx=\prod_j\int_\mathbb{R}f_j^*(x_j)g_j(x_j)\,\mathrm{d}x_j \\
            &= \prod_j\int_\mathbb{R}f_j^*(x_j)g_j(x_j)\,\mathrm{d}x_j &&\mid \int_\mathbb{R}f_j^*(x_j)g_j(x_j)\,\mathrm{d}x_j=\braket{f_j|g_j}_{L^2(\mathbb{R}, \mathbb{K})} \\
            &= \prod_j\braket{f_j|g_j}_{L^2(\mathbb{R}, \mathbb{K})}
        \end{aligned}
    $$
    
    $$
        \begin{aligned}
            &\|f\|_{L^2(\mathbb{R}^d, \mathbb{K})}^2 &&\mid \|f\|_{L^2(\mathbb{R}^d, \mathbb{K})}^2=\braket{f|f}_{L^2(\mathbb{R}^d, \mathbb{K})} \\
            &= \braket{f|f}_{L^2(\mathbb{R}^d, \mathbb{K})} &&\mid \braket{f|f}_{L^2(\mathbb{R}^d, \mathbb{K})}=\prod_j\braket{f_j|f_j}_{L^2(\mathbb{R}, \mathbb{K})} \\
            &= \prod_j\braket{f_j|f_j}_{L^2(\mathbb{R}, \mathbb{K})} &&\mid \braket{f_j|f_j}_{L^2(\mathbb{R}, \mathbb{K})}=\|f_j\|_{L^2(\mathbb{R}, \mathbb{K})}^2 \\
            &= \prod_j\|f_j\|_{L^2(\mathbb{R}, \mathbb{K})}^2
        \end{aligned}
    $$
    
    $$
        \begin{aligned}
            &\mathcal{F}[f](k) &&\mid \mathcal{F}[f](k)=\lim_{R\to\infty}\frac{1}{\sqrt{2\pi}^d}\int_{\mathbb{R}^d}e^{-i\braket{x|k}_2}f(x)1_{[\pm R]^d}(x)\,\mathrm{d}^dx \\
            &= \lim_{R\to\infty}\frac{1}{\sqrt{2\pi}^d}\int_{\mathbb{R}^d}e^{-i\braket{x|k}_2}f(x)1_{[\pm R]^d}(x)\,\mathrm{d}^dx &&\mid f(x)=\prod_jf_j(x_j), \ 1_{[\pm R]^d}(x)=\prod_l1_{[\pm R]}(x_l) \\
            &= \lim_{R\to\infty}\frac{1}{\sqrt{2\pi}^d}\int_{\mathbb{R}^d}e^{-i\braket{x|k}_2}\prod_jf_j(x_j)\prod_l1_{[\pm R]}(x_l)\,\mathrm{d}^dx &&\mid \prod_jf_j(x_j)\prod_l1_{[\pm R]}(x_l)=\prod_jf_j(x_j)1_{[\pm R]}(x_j) \\
            &= \lim_{R\to\infty}\frac{1}{\sqrt{2\pi}^d}\int_{\mathbb{R}^d}e^{-i\braket{x|k}_2}\prod_jf_j(x_j)1_{[\pm R]}(x_j)\,\mathrm{d}^dx &&\mid \braket{x|k}_2=\sum_jx_jk_j \\
            &= \lim_{R\to\infty}\frac{1}{\sqrt{2\pi}^d}\int_{\mathbb{R}^d}e^{-i\sum_jx_jk_j}\prod_jf_j(x_j)1_{[\pm R]}(x_j)\,\mathrm{d}^dx &&\mid e^{-i\sum_jx_jk_j}=\prod_je^{-ix_jk_j} \\
            &= \lim_{R\to\infty}\frac{1}{\sqrt{2\pi}^d}\int_{\mathbb{R}^d}\prod_je^{-ix_jk_j}f_j(x_j)1_{[\pm R]}(x_j)\,\mathrm{d}^dx &&\mid \lim_{R\to\infty}\int_{\mathbb{R}^d}\prod_je^{-ix_jk_j}f_j(x_j)1_{[\pm R]}(x_j)\,\mathrm{d}^dx=\prod_j\lim_{R\to\infty}\int_\mathbb{R}e^{-ix_jk_j}f_j(x_j)1_{[\pm R]}(x_j)\,\mathrm{d}x_j \\
            &= \prod_j\lim_{R\to\infty}\frac{1}{\sqrt{2\pi}}\int_\mathbb{R}e^{-ix_jk_j}f_j(x_j)1_{[\pm R]}(x_j)\,\mathrm{d}x_j &&\mid \lim_{R\to\infty}\frac{1}{\sqrt{2\pi}}\int_\mathbb{R}e^{-ix_jk_j}f_j(x_j)1_{[\pm R]}(x_j)\,\mathrm{d}x_j=\mathcal{F}[f_j](k_j) \\
            &= \prod_j\mathcal{F}[f_j](k_j)
        \end{aligned}
    $$
    
    $$
        \begin{aligned}
            &\braket{\hat{T}}_f &&\mid \braket{\hat{T}}_f=\frac{1}{2}\int_{\mathbb{R}^d}\|k\mathcal{F}[f](k)\|_2^2\,\mathrm{d}^dk \\
            &= \frac{1}{2}\int_{\mathbb{R}^d}\|k\mathcal{F}[f](k)\|_2^2\,\mathrm{d}^dk &&\mid \|k\mathcal{F}[f](k)\|_2^2=\|k\|_2^2|\mathcal{F}[f](k)|^2 \\
            &= \frac{1}{2}\int_{\mathbb{R}^d}\|k\|_2^2|\mathcal{F}[f](k)|^2\,\mathrm{d}^dk &&\mid \|k\|_2^2=\sum_jk_j^2, \ \mathcal{F}[f](k)=\prod_l\mathcal{F}[f_l](k_l) \\
            &= \frac{1}{2}\int_{\mathbb{R}^d}\sum_jk_j^2|\prod_l\mathcal{F}[f_l](k_l)|^2\,\mathrm{d}^dk &&\mid |\prod_l\mathcal{F}[f_l](k_l)|^2=\prod_l|\mathcal{F}[f_l](k_l)|^2 \\
            &= \frac{1}{2}\int_{\mathbb{R}^d}\sum_jk_j^2\prod_l|\mathcal{F}[f_l](k_l)|^2\,\mathrm{d}^dk &&\mid \prod_l|\mathcal{F}[f_l](k_l)|^2=|\mathcal{F}[f_j](k_j)|^2\prod_{l\neq j}|\mathcal{F}[f_l](k_l)|^2 \\
            &= \frac{1}{2}\int_{\mathbb{R}^d}\sum_jk_j^2|\mathcal{F}[f_j](k_j)|^2\prod_{l\neq j}|\mathcal{F}[f_l](k_l)|^2\,\mathrm{d}^dk &&\mid \int_{\mathbb{R}^d}\sum_jk_j^2|\mathcal{F}[f_j](k_j)|^2\prod_{l\neq j}|\mathcal{F}[f_l](k_l)|^2\,\mathrm{d}^dk=\sum_j\int_\mathbb{R}k_j^2|\mathcal{F}[f_j](k_j)|^2\,\mathrm{d}k_j\prod_{l\neq j}\int_\mathbb{R}|\mathcal{F}[f_l](k_l)|^2\,\mathrm{d}k_l \\
            &= \sum_j\frac{1}{2}\int_\mathbb{R}k_j^2|\mathcal{F}[f_j](k_j)|^2\,\mathrm{d}k_j\prod_{l\neq j}\int_\mathbb{R}|\mathcal{F}[f_l](k_l)|^2\,\mathrm{d}k_l &&\mid \frac{1}{2}\int_\mathbb{R}k_j^2|\mathcal{F}[f_j](k_j)|^2\,\mathrm{d}k_j=\braket{\hat{T}}_{f_j}, \ \int_\mathbb{R}|\mathcal{F}[f_l](k_l)|^2\,\mathrm{d}k_l=\|\mathcal{F}[f_l]\|_{L^2(\mathbb{R}, \mathbb{C})}^2 \\
            &= \sum_j\braket{\hat{T}}_{f_j}\prod_{l\neq j}\|\mathcal{F}[f_l]\|_{L^2(\mathbb{R}, \mathbb{C})}^2 &&\mid \|\mathcal{F}[f_l]\|_{L^2(\mathbb{R}, \mathbb{C})}^2=\|f_l\|_{L^2(\mathbb{R}, \mathbb{K})}^2 \\
            &= \sum_j\braket{\hat{T}}_{f_j}\prod_{l\neq j}\|f_l\|_{L^2(\mathbb{R}, \mathbb{K})}^2
        \end{aligned}
    $$

??? warning "Further?"

    $$
        \begin{aligned}
            &\sum_j\braket{\hat{T}}_{f_j}\prod_{l\neq j}\|f_l\|_{L^2(\mathbb{R}, \mathbb{K})}^2 &&\mid \braket{\hat{T}}_{f_j}=\braket{\hat{T}}_{f_j}\frac{\|f_j\|_{L^2(\mathbb{R}, \mathbb{K})}^2}{\|f_j\|_{L^2(\mathbb{R}, \mathbb{K})}^2} \\
            &= \sum_j\braket{\hat{T}}_{f_j}\frac{\|f_j\|_{L^2(\mathbb{R}, \mathbb{K})}^2}{\|f_j\|_{L^2(\mathbb{R}, \mathbb{K})}^2}\prod_{l\neq j}\|f_l\|_{L^2(\mathbb{R}, \mathbb{K})}^2 &&\mid \|f_j\|_{L^2(\mathbb{R}, \mathbb{K})}^2\prod_{l\neq j}\|f_l\|_{L^2(\mathbb{R}, \mathbb{K})}^2=\prod_l\|f_l\|_{L^2(\mathbb{R}, \mathbb{K})}^2 \\
            &= \sum_j\frac{\braket{\hat{T}}_{f_j}}{\|f_j\|_{L^2(\mathbb{R}, \mathbb{K})}^2}\prod_l\|f_l\|_{L^2(\mathbb{R}, \mathbb{K})}^2 &&\mid \prod_l\|f_l\|_{L^2(\mathbb{R}, \mathbb{K})}^2=\|f\|_{L^2(\mathbb{R}^d, \mathbb{K})}^2 \\
            &= \sum_j\frac{\braket{\hat{T}}_{f_j}}{\|f_j\|_{L^2(\mathbb{R}, \mathbb{K})}^2}\|f\|_{L^2(\mathbb{R}^d, \mathbb{K})}^2 \\
            &= \|f\|_{L^2(\mathbb{R}^d, \mathbb{K})}^2\sum_j\frac{\braket{\hat{T}}_{f_j}}{\|f_j\|_{L^2(\mathbb{R}, \mathbb{K})}^2}
        \end{aligned}
    $$
    
    with $\frac{0}{0}=0$

## Gaussians

### Definition

$$
    \sqrt{\mathcal{N}(\mu, \sigma^2)} = \frac{1}{\sqrt[4]{2\pi\sigma^2}^d}e^{-\frac{\|\,\cdot\,-\mu\|_2^2}{4\sigma^2}} \in L^2(\mathbb{R}^d, \mathbb{R}) \qquad \begin{aligned}
        \mu &\in \mathbb{R}^d \\
        \sigma &\in \mathbb{R}^+
    \end{aligned}
$$

### Properties

$$
    \begin{aligned}
        \sqrt{\mathcal{N}(\mu, \sigma^2)} &= \prod_j\sqrt{\mathcal{N}(\mu_j, \sigma^2)(\,\cdot\,_j)} & \mathcal{F}\left[\sqrt{\mathcal{N}(\mu, \sigma^2)}\right] &= e^{-i\braket{\mu|\,\cdot\,}_2}\sqrt{\mathcal{N}\left(0, \frac{1}{4\sigma^2}\right)} \\
        \left\|\sqrt{\mathcal{N}(\mu, \sigma^2)}\right\|_{L^2(\mathbb{R}^d, \mathbb{R})}^2 &= 1 & \braket{\hat{T}}_{\sqrt{\mathcal{N}(\mu, \sigma^2)}} &= \frac{d}{8\sigma^2}
    \end{aligned}
$$

??? note "Proof"

    $$
        \begin{aligned}
            &\sqrt{\mathcal{N}(\mu, \sigma^2)}(x) &&\mid \sqrt{\mathcal{N}(\mu, \sigma^2)}=\frac{1}{\sqrt[4]{2\pi\sigma^2}^d}e^{-\frac{\|\,\cdot\,-\mu\|_2^2}{4\sigma^2}} \\
            &= \frac{1}{\sqrt[4]{2\pi\sigma^2}^d}e^{-\frac{\|x-\mu\|_2^2}{4\sigma^2}} &&\mid \|x-\mu\|_2^2=\sum_j|x_j-\mu_j|^2 \\
            &= \frac{1}{\sqrt[4]{2\pi\sigma^2}^d}e^{-\frac{\sum_j|x_j-\mu_j|^2}{4\sigma^2}} &&\mid e^{-\frac{\sum_j|x_j-\mu_j|^2}{4\sigma^2}}=\prod_je^{-\frac{|x_j-\mu_j|^2}{4\sigma^2}} \\
            &= \frac{1}{\sqrt[4]{2\pi\sigma^2}^d}\prod_je^{-\frac{|x_j-\mu_j|^2}{4\sigma^2}} &&\mid \frac{1}{\sqrt[4]{2\pi\sigma^2}^d}=\prod_j\frac{1}{\sqrt[4]{2\pi\sigma^2}} \\
            &= \prod_j\frac{1}{\sqrt[4]{2\pi\sigma^2}}e^{-\frac{|x_j-\mu_j|^2}{4\sigma^2}} &&\mid \frac{1}{\sqrt[4]{2\pi\sigma^2}}e^{-\frac{|x_j-\mu_j|^2}{4\sigma^2}}=\sqrt{\mathcal{N}(\mu_j, \sigma^2)(x_j)} \\
            &= \prod_j\sqrt{\mathcal{N}(\mu_j, \sigma^2)(x_j)}
        \end{aligned}
    $$
    
    $$
        \begin{aligned}
            &\left\|\sqrt{\mathcal{N}(\mu, \sigma^2)}\right\|_{L^2(\mathbb{R}^d, \mathbb{R})}^2 &&\mid \left\|\sqrt{\mathcal{N}(\mu, \sigma^2)}\right\|_{L^2(\mathbb{R}^d, \mathbb{R})}^2=\int_{\mathbb{R}^d}\left|\sqrt{\mathcal{N}(\mu, \sigma^2)(x)}\right|^2\,\mathrm{d}^dx \\
            &= \int_{\mathbb{R}^d}\left|\sqrt{\mathcal{N}(\mu, \sigma^2)(x)}\right|^2\,\mathrm{d}^dx &&\mid \int_{\mathbb{R}^d}\left|\sqrt{\mathcal{N}(\mu, \sigma^2)(x)}\right|^2\,\mathrm{d}^dx=\int_{\mathbb{R}^d}\mathcal{N}(\mu, \sigma^2)(x)\,\mathrm{d}^dx \\
            &= \int_{\mathbb{R}^d}\mathcal{N}(\mu, \sigma^2)(x)\,\mathrm{d}^dx &&\mid \int_{\mathbb{R}^d}\mathcal{N}(\mu, \sigma^2)(x)\,\mathrm{d}^dx=\left\|\mathcal{N}(\mu, \sigma^2)\right\|_{L^1(\mathbb{R}^d, \mathbb{R})} \\
            &= \left\|\mathcal{N}(\mu, \sigma^2)\right\|_{L^1(\mathbb{R}^d, \mathbb{R})} &&\mid \left\|\mathcal{N}(\mu, \sigma^2)\right\|_{L^1(\mathbb{R}^d, \mathbb{R})}=1 \\
            &= 1
        \end{aligned}
    $$
    
    $$
        \begin{aligned}
            &\mathcal{F}\left[\sqrt{\mathcal{N}(\mu, \sigma^2)}\right](k) &&\mid \sqrt{\mathcal{N}(\mu, \sigma^2)(x)}=\prod_j\sqrt{\mathcal{N}(\mu_j, \sigma^2)(x_j)} \\
            &= \mathcal{F}\left[\prod_j\sqrt{\mathcal{N}(\mu_j, \sigma^2)(\,\cdot\,_j)}\right](k) &&\mid \mathcal{F}\left[\prod_j\sqrt{\mathcal{N}(\mu_j, \sigma^2)(\,\cdot\,_j)}\right](k)=\prod_j\mathcal{F}\left[\sqrt{\mathcal{N}(\mu_j, \sigma^2)}\right](k_j) \\
            &= \prod_j\mathcal{F}\left[\sqrt{\mathcal{N}(\mu_j, \sigma^2)}\right](k_j) &&\mid \sqrt{\mathcal{N}(\mu_j, \sigma^2)}=\frac{1}{\sqrt[4]{2\pi\sigma^2}}e^{-\frac{|\,\cdot\,-\mu_j|^2}{4\sigma^2}} \\
            &= \prod_j\mathcal{F}\left[\frac{1}{\sqrt[4]{2\pi\sigma^2}}e^{-\frac{|\,\cdot\,-\mu_j|^2}{4\sigma^2}}\right](k_j) &&\mid \frac{|\,\cdot\,-\mu_j|^2}{4\sigma^2}=\frac{\left|\frac{\,\cdot\,-\mu_j}{\sqrt{2}\sigma}\right|^2}{2} \\
            &= \prod_j\mathcal{F}\left[\frac{1}{\sqrt[4]{2\pi\sigma^2}}e^{-\frac{\left|\frac{\,\cdot\,-\mu_j}{\sqrt{2}\sigma}\right|^2}{2}}\right](k_j) &&\mid \mathcal{F}\left[\frac{1}{\sqrt[4]{2\pi\sigma^2}}e^{-\frac{\left|\frac{\,\cdot\,-\mu_j}{\sqrt{2}\sigma}\right|^2}{2}}\right](k_j)=\frac{\sqrt{2}\sigma}{\sqrt[4]{2\pi\sigma^2}}e^{-i\mu_jk_j}\mathcal{F}\left[e^{-\frac{|\,\cdot\,|^2}{2}}\right]\left(\sqrt{2}\sigma k_j\right) \\
            &= \prod_j\frac{\sqrt{2}\sigma}{\sqrt[4]{2\pi\sigma^2}}e^{-i\mu_jk_j}\mathcal{F}\left[e^{-\frac{|\,\cdot\,|^2}{2}}\right]\left(\sqrt{2}\sigma k_j\right) &&\mid \mathcal{F}\left[e^{-\frac{|\,\cdot\,|^2}{2}}\right]=e^{-\frac{|\,\cdot\,|^2}{2}} \\
            &= \prod_j\frac{\sqrt{2}\sigma}{\sqrt[4]{2\pi\sigma^2}}e^{-i\mu_jk_j}e^{-\frac{|\sqrt{2}\sigma k_j|^2}{2}} &&\mid \frac{|\sqrt{2}\sigma k_j|^2}{2}=\sigma^2k_j^2=\frac{k_j^2}{4\frac{1}{4\sigma^2}}, \ \frac{\sqrt{2}\sigma}{\sqrt[4]{2\pi\sigma^2}}=\frac{1}{\sqrt[4]{2\pi\frac{1}{4\sigma^2}}} \\
            &= \prod_je^{-i\mu_jk_j}\frac{1}{\sqrt[4]{2\pi\frac{1}{4\sigma^2}}}e^{-\frac{k_j^2}{4\frac{1}{4\sigma^2}}} &&\mid \frac{1}{\sqrt[4]{2\pi\frac{1}{4\sigma^2}}}e^{-\frac{k_j^2}{4\frac{1}{4\sigma^2}}}=\sqrt{\mathcal{N}\left(0, \frac{1}{4\sigma^2}\right)(k_j)} \\
            &= \prod_je^{-i\mu_jk_j}\sqrt{\mathcal{N}\left(0, \frac{1}{4\sigma^2}\right)(k_j)} &&\mid \prod_je^{-i\mu_jk_j}=e^{-i\sum_j\mu_jk_j} \\
            &= e^{-i\sum_j\mu_jk_j}\prod_j\sqrt{\mathcal{N}\left(0, \frac{1}{4\sigma^2}\right)(k_j)} &&\mid \sum_j\mu_jk_j=\braket{\mu|k}_2 \\
            &= e^{-i\braket{\mu|k}_2}\prod_j\sqrt{\mathcal{N}\left(0, \frac{1}{4\sigma^2}\right)(k_j)} &&\mid \prod_j\sqrt{\mathcal{N}\left(0, \frac{1}{4\sigma^2}\right)(k_j)}=\sqrt{\mathcal{N}\left(0, \frac{1}{4\sigma^2}\right)(k)} \\
            &= e^{-i\braket{\mu|k}_2}\sqrt{\mathcal{N}\left(0, \frac{1}{4\sigma^2}\right)(k)}
        \end{aligned}
    $$
    
    $$
        \begin{aligned}
            &\braket{\hat{T}}_{\sqrt{\mathcal{N}(\mu, \sigma^2)}} &&\mid \braket{\hat{T}}_{\sqrt{\mathcal{N}(\mu, \sigma^2)}}=\frac{1}{2}\int_{\mathbb{R}^d}\left\|k\mathcal{F}\left[\sqrt{\mathcal{N}(\mu, \sigma^2)}\right](k)\right\|_2^2\,\mathrm{d}^dk \\
            &= \frac{1}{2}\int_{\mathbb{R}^d}\left\|k\mathcal{F}\left[\sqrt{\mathcal{N}(\mu, \sigma^2)}\right](k)\right\|_2^2\,\mathrm{d}^dk &&\mid \mathcal{F}\left[\sqrt{\mathcal{N}(\mu, \sigma^2)}\right](k)=e^{-i\braket{\mu|k}_2}\sqrt{\mathcal{N}\left(0, \frac{1}{4\sigma^2}\right)(k)} \\
            &= \frac{1}{2}\int_{\mathbb{R}^d}\left\|ke^{-i\braket{\mu|k}_2}\sqrt{\mathcal{N}\left(0, \frac{1}{4\sigma^2}\right)(k)}\right\|_2^2\,\mathrm{d}^dk &&\mid \left\|ke^{-i\braket{\mu|k}_2}\sqrt{\mathcal{N}\left(0, \frac{1}{4\sigma^2}\right)(k)}\right\|_2^2=\|k\|_2^2\left|e^{-i\braket{\mu|k}_2}\sqrt{\mathcal{N}\left(0, \frac{1}{4\sigma^2}\right)(k)}\right|^2 \\
            &= \frac{1}{2}\int_{\mathbb{R}^d}\|k\|_2^2\left|e^{-i\braket{\mu|k}_2}\sqrt{\mathcal{N}\left(0, \frac{1}{4\sigma^2}\right)(k)}\right|^2\,\mathrm{d}^dk &&\mid |e^{-i\braket{\mu|k}_2}|=1 \\
            &= \frac{1}{2}\int_{\mathbb{R}^d}\|k\|_2^2\,\mathcal{N}\left(0, \frac{1}{4\sigma^2}\right)(k)\,\mathrm{d}^dk &&\mid \int_{\mathbb{R}^d}\|k\|_2^2\,\mathcal{N}\left(0, \frac{1}{4\sigma^2}\right)(k)\,\mathrm{d}^dk=E_{\mathcal{N}\left(0, \frac{1}{4\sigma^2}\right)}[\|k\|_2^2] \\
            &= \frac{1}{2}E_{\mathcal{N}\left(0, \frac{1}{4\sigma^2}\right)}[\|k\|_2^2] &&\mid E_{\mathcal{N}\left(0, \frac{1}{4\sigma^2}\right)}[\|k\|_2^2]=\frac{d}{4\sigma^2} \\
            &= \frac{d}{8\sigma^2}
        \end{aligned}
    $$

## Indicator function

### Definition

$$
    1_A(x)=\begin{cases}
        1 & x\in A \\
        0 & x\notin A
    \end{cases} \qquad 1_A\in L^2(\mathbb{R}^d, \mathbb{R}) \qquad A\subset\mathbb{R}^d, \ \text{Vol}\,A<\infty
$$

### Properties

$$
    \begin{aligned}
        1_{A^d} &= \prod_j1_A(\,\cdot\,_j) & \mathcal{F}\left[1_{[\pm a]^d}\right](k) &= \sqrt{\frac{2}{\pi}}^d\prod_j\frac{\sin ak_j}{k_j} & A &\subset \mathbb{R} \\
        \|1_{A^d}\|_{L^2(\mathbb{R}^d, \mathbb{R})}^2 &= \text{Vol}\,A^d & \braket{\hat{T}}_{1_{[\pm a]^d}} &= \infty & a &\in \mathbb{R}^+
    \end{aligned}
$$

??? note "Proof"

    $$
        \begin{aligned}
            &1_{A^d}(x) &&\mid x\in A^d\Leftrightarrow x_j\in A \ \forall j \\
            &= \begin{cases}
                1 & x_j\in A \ \forall j \\
                0 & \exists j: x_j\notin A
            \end{cases} &&\mid 1_A(x_j)\in\{0, 1\} \\
            &= \prod_j1_A(x_j)
        \end{aligned}
    $$
    
    $$
        \begin{aligned}
            &\mathcal{F}\left[1_{[\pm a]^d}\right](k) &&\mid \mathcal{F}\left[1_{[\pm a]^d}\right](k)=\frac{1}{\sqrt{2\pi}^d}\int_{\mathbb{R}^d}e^{-i\braket{x|k}_2}1_{[\pm a]^d}(x)\,\mathrm{d}^dx \\
            &= \frac{1}{\sqrt{2\pi}^d}\int_{\mathbb{R}^d}e^{-i\braket{x|k}_2}1_{[\pm a]^d}(x)\,\mathrm{d}^dx &&\mid 1_{[\pm a]^d}(x)=0 \ \forall x\notin[\pm a]^d \\
            &= \frac{1}{\sqrt{2\pi}^d}\int_{[\pm a]^d}e^{-i\braket{x|k}_2}\,\mathrm{d}^dx &&\mid \braket{x|k}_2=\sum_jx_jk_j \\
            &= \frac{1}{\sqrt{2\pi}^d}\int_{[\pm a]^d}e^{-i\sum_jx_jk_j}\,\mathrm{d}^dx &&\mid e^{-i\sum_jx_jk_j}=\prod_je^{-ix_jk_j} \\
            &= \frac{1}{\sqrt{2\pi}^d}\int_{[\pm a]^d}\prod_je^{-ix_jk_j}\,\mathrm{d}^dx &&\mid \int_{[\pm a]^d}\prod_je^{-ix_jk_j}\,\mathrm{d}^dx=\prod_j\int_{-a}^ae^{-ix_jk_j}\,\mathrm{d}x_j \\
            &= \frac{1}{\sqrt{2\pi}^d}\prod_j\int_{-a}^ae^{-ix_jk_j}\,\mathrm{d}x_j &&\mid \int_{-a}^ae^{-ix_jk_j}\,\mathrm{d}x_j=\left.\frac{e^{-i\,\cdot\,k_j}}{-ik_j}\right|_{-a}^a \\
            &= \frac{1}{\sqrt{2\pi}^d}\prod_j\left.\frac{e^{-i\,\cdot\,k_j}}{-ik_j}\right|_{-a}^a &&\mid \left.\frac{e^{-i\,\cdot\,k_j}}{-ik_j}\right|_{-a}^a=\frac{e^{+iak_j}-e^{-iak_j}}{ik_j} \\
            &= \frac{1}{\sqrt{2\pi}^d}\prod_j\frac{e^{+iak_j}-e^{-iak_j}}{ik_j} &&\mid \frac{e^{+iak_j}-e^{-iak_j}}{ik_j}=2\frac{\sin ak_j}{k_j} \\
            &= \frac{1}{\sqrt{2\pi}^d}\prod_j2\frac{\sin ak_j}{k_j} &&\mid \frac{2}{\sqrt{2\pi}}=\sqrt{\frac{2}{\pi}} \\
            &= \sqrt{\frac{2}{\pi}}^d\prod_j\frac{\sin ak_j}{k_j}
        \end{aligned}
    $$
    
    $$
        \begin{aligned}
            &\|1_A\|_{L^2(\mathbb{R}^d, \mathbb{R})}^2 &&\mid \|f\|_{L^2(\mathbb{R}^d, \mathbb{R})}^2=\int_{\mathbb{R}^d}|f(x)|^2\,\mathrm{d}^dx \\
            &= \int_{\mathbb{R}^d}|1_A(x)|^2\,\mathrm{d}^dx &&\mid |1_A(x)|^2=1_A(x) \\
            &= \int_{\mathbb{R}^d}1_A(x)\,\mathrm{d}^dx &&\mid 1_A(x)=0 \ \forall x\notin A \\
            &= \int_A1\,\mathrm{d}^dx &&\mid \int_A1\,\mathrm{d}^dx=\text{Vol}\,A \\
            &= \text{Vol}\,A
        \end{aligned}
    $$
    
    $$
        \begin{aligned}
            &\braket{\hat{T}}_{1_{[\pm a]^d}} &&\mid \braket{\hat{T}}_f=\frac{1}{2}\int_{\mathbb{R}^d}\|k\mathcal{F}[f](k)\|_2^2\,\mathrm{d}^dk \\
            &= \frac{1}{2}\int_{\mathbb{R}^d}\left\|k\mathcal{F}\left[1_{[\pm a]^d}\right](k)\right\|_2^2\,\mathrm{d}^dk &&\mid \mathcal{F}\left[1_{[\pm a]^d}\right](k)=\sqrt{\frac{2}{\pi}}^d\prod_j\frac{\sin ak_j}{k_j} \\
            &= \frac{1}{2}\int_{\mathbb{R}^d}\left\|k\sqrt{\frac{2}{\pi}}^d\prod_j\frac{\sin ak_j}{k_j}\right\|_2^2\,\mathrm{d}^dk &&\mid \left\|k\sqrt{\frac{2}{\pi}}^d\prod_j\frac{\sin ak_j}{k_j}\right\|_2^2=\frac{2^d}{\pi^d}\sum_lk_l^2\prod_j\frac{\sin^2ak_j}{k_j^2} \\
            &= \frac{2^{d-1}}{\pi^d}\int_{\mathbb{R}^d}\sum_lk_l^2\prod_j\frac{\sin^2ak_j}{k_j^2}\,\mathrm{d}^dk &&\mid k_l^2\prod_j\frac{\sin^2ak_j}{k_j^2}=\sin^2ak_l\prod_{j\neq l}\frac{\sin^2ak_j}{k_j^2} \\
            &= \frac{2^{d-1}}{\pi^d}\sum_l\int_{\mathbb{R}^d}\sin^2ak_l\prod_{j\neq l}\frac{\sin^2ak_j}{k_j^2}\,\mathrm{d}^dk &&\mid \text{Tonelli, integrand}\geq0 \\
            &= \frac{2^{d-1}}{\pi^d}\sum_l\int_\mathbb{R}\sin^2ak_l\,\mathrm{d}k_l\prod_{j\neq l}\int_\mathbb{R}\frac{\sin^2ak_j}{k_j^2}\,\mathrm{d}k_j &&\mid \int_\mathbb{R}\frac{\sin^2ak}{k^2}\,\mathrm{d}k=\pi a \\
            &= \frac{2^{d-1}}{\pi^d}\sum_l\int_\mathbb{R}\sin^2ak_l\,\mathrm{d}k_l\prod_{j\neq l}\pi a \\
            &= \frac{2^{d-1}}{\pi^d}\sum_l(\pi a)^{d-1}\int_\mathbb{R}\sin^2ak\,\mathrm{d}k \\
            &= \frac{d(2a)^{d-1}}{\pi}\int_\mathbb{R}\sin^2ak\,\mathrm{d}k &&\mid \int_\mathbb{R}\sin^2ak\,\mathrm{d}k=\infty \\
            &= \infty
        \end{aligned}
    $$

## Position space

Wavefunction

$$
    \psi(x) = \braket{x | \psi}
$$

Hermite functions

$$
    h_j(x) = \frac{e^\frac{-x^2}{2}}{\sqrt{2^jj!\sqrt{\pi}}}H_j(x)
$$

## Operators

Hamiltonian

$$
    \hat{H} = \hat{T} + \hat{V}
$$

Density operator

$$
    \hat{\rho} = \sum_k\ket{\phi_k}\bra{\phi_k}
$$

Kinetic energy

$$
    \hat{T} = \frac{\vec{p}^2}{2m}
$$
