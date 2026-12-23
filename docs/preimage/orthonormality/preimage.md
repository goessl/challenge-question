# Preimage

## Objective

Study the kinetic energy for the orthonormality restricted preimage

$$
    \mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)_\perp = \left\{\braket{\hat{T}}_\Phi \mid \Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)_\perp\right\}
$$

## Unattainable zero

Zero kinetic energy is unattainable for a non-empty orthonormal ensemble.

$$
    N\neq0 \qquad \Rightarrow \qquad 0\notin\mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)_\perp
$$

??? note "Proof"

    TODO
    
    $$
        \begin{aligned}
            \braket{\hat{T}}_\Phi &= \sum_{\phi\in\Phi}\braket{\hat{T}}_\phi \\
            &= 0 \\
            &\Leftrightarrow \braket{\hat{T}}_\phi \\
            &= \frac{1}{2}\int_{\mathbb{R}^d}\|k\mathcal{F}[\phi](k)\|_2^2\,\mathrm{d}^dk \\
            &= 0 \\
            &\Leftrightarrow \mathcal{F}[\phi] = 0\\
            &\Leftrightarrow \phi=0
        \end{aligned}
    $$
    
    $\mathcal{F}[\phi]=\delta$ possible but then $\phi\notin L^2(\mathbb{R}^d, \mathbb{K})$

## Solution

!!! tip "Solution"

    $$
        \begin{aligned}
            \mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)_\perp &= ]0, \infty] \qquad N\in\mathbb{N}^+ \\
            T(\mathbb{R}^d, \mathbb{K}, N)_\perp &= 0 \qquad N\in\mathbb{N}_0
        \end{aligned}
    $$

??? note "Proof"

    $$
        ]0, \infty] \subseteq \mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)_\perp \subseteq \mathcal{T}(\mathbb{R}^d, \mathbb{K}, N) = [0, \infty]
    $$
    
    - $]0, \infty] \subseteq \mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)_\perp$
    
        As a starting ensemble take the first $N$ Hermite functions:
        
        $$
            \Phi = \{h_k\}_{k=0}^{N-1}
        $$
        
        which are known to be orthonormal and with their kinetic energy
        
        $$
            \begin{aligned}
                \braket{\hat{T}}_\Phi &= \sum_{\phi\in\Phi}\braket{\hat{T}}_\phi \\
                &= \sum_{k=0}^{N-1}\braket{\hat{T}}_{h_k} \\
                &= \sum_{k=0}^{N-1}\frac{1}{2}\left(k+\frac{1}{2}\right) \\
                &= \frac{1}{2}\sum_{k=0}^{N-1}\left(k+\frac{1}{2}\right) \\
                &= \frac{N^2}{4}
            \end{aligned}
        $$
        
        With the unitary transformation
        
        $$
            \phi(x)\mapsto\frac{1}{\sqrt{s}}\phi\left(\frac{x}{s}\right) \qquad \braket{\hat{T}}_\phi\mapsto\frac{\braket{\hat{T}}_\phi}{s^2}
        $$
        
        all values $]0,\infty[$ can be sweeped through.
        
        $0$ can only be attained by the zero ensemble, which is not normalised.
        
        For infinite kinetic energy -> indicator functions.
