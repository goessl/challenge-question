# Squiggly Relations

## Kinetic energy

$$
    \begin{aligned}
        \braket{\hat{T}}_\phi, \braket{\hat{T}}_\Phi &\in[0,\infty] \\
        \mathcal{T}(\mathbb{R}^d, \mathbb{K}, N) &\subseteq[0,\infty] \\
        T(\mathbb{R}^d, \mathbb{K}, N) &\in[0,\infty]
    \end{aligned}
$$

($\mathcal{T}\subseteq\mathbb{R}\cup\{\pm\infty\}$ actually also necessary for the definition $T=\inf\mathcal{T}$.)

??? note "Proof"

    $$
        \begin{aligned}
            \braket{\hat{T}}_\phi &= \frac{1}{2}\int_{\mathbb{R}^d}\|k\mathcal{F}[\phi](k)\|_2^2\,\mathrm{d}^dk \\
            &\qquad\mid \|k\mathcal{F}[\phi](k)\|_2^2\in\mathbb{R}_0^+ \\
            &\in[0,\infty] \\
            \braket{\hat{T}}_\Phi &= \sum_{\phi\in\Phi}\braket{\hat{T}}_\phi \\
            &\qquad\mid \braket{\hat{T}}_\phi\in[0,\infty] \\
            &\in[0,\infty]
        \end{aligned}
    $$
    
    $$
        \begin{aligned}
            \mathcal{T}(\mathbb{R}^d, \mathbb{K}, N) &= \{\braket{\hat{T}}_\Phi \mid \Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)\} \\
            &\qquad\mid \braket{\hat{T}}_\Phi\in[0,\infty] \\
            &\qquad\mid \{f(x)\mid x\in A\subseteq\text{dom}\,f\} \subseteq\text{ran}\,f \\
            &\subseteq [0,\infty]
        \end{aligned}
    $$
    
    $$
        \begin{aligned}
            T(\mathbb{R}^d, \mathbb{K}, N) &= \inf\mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)\cup\{\infty\} \\
            &\qquad\mid \mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)\subseteq[0,\infty] \\
            &\qquad\mid A\subseteq\mathbb{R}\cup\{\pm\infty\} \Rightarrow \ \inf A\cup\{\infty\}\in\overline{A}\cup\{\infty\} \\
            &\in\overline{[0,\infty]}\cup\{\infty\} \\
            &\qquad\mid \overline{[0,\infty]}=[0,\infty] \ \mid [0,\infty]\cup\{\infty\}=[0,\infty] \\
            &= [0,\infty]
        \end{aligned}
    $$

## Restrictions

$$
    P\subseteq Q \qquad \Rightarrow \qquad \begin{aligned}
        \mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)_Q &\subseteq \mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)_P \\
        \mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)_Q &\subseteq \mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)_P \\
        T(\mathbb{R}^d, \mathbb{K}, N)_Q &\geq T(\mathbb{R}^d, \mathbb{K}, N)_P
    \end{aligned}
$$

??? note "Proof"

    $$
        \begin{aligned}
            \mathbf\Phi(\mathbb{R}^d,\mathbb{K},N)_Q &= \left\{\Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N) \mid \bigwedge_{q\in Q}q(\Phi)\right\} \\
            &\qquad\mid \{x\in A \mid \bigwedge_{p\in P}p(x)\}=\bigcap_{p\in P}\{x\in A \mid p(x)\} \\
            &= \bigcap_{q\in Q}\mathbf\Phi(\mathbb{R}^d,\mathbb{K},N)_q \\
            &\qquad\mid A\subseteq B \ \Rightarrow \ B=A\cup(B\setminus A) \\
            &= \bigcap_{p\in P}\mathbf\Phi(\mathbb{R}^d,\mathbb{K},N)_p\cap\bigcap_{q\in Q\setminus P}\mathbf\Phi(\mathbb{R}^d,\mathbb{K},N)_q \\
            &\qquad\mid A\cap B\subseteq A \\
            &\subseteq \bigcap_{p\in P}\mathbf\Phi(\mathbb{R}^d,\mathbb{K},N)_p \\
            &= \left\{\Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N) \mid \bigwedge_{p\in P}p(\Phi)\right\} \\
            &= \mathbf\Phi(\mathbb{R}^d,\mathbb{K},N)_P
        \end{aligned}
    $$
    
    $$
        \begin{aligned}
            \mathcal T(\mathbb{R}^d,\mathbb{K},N)_Q &= \left\{\braket{\hat{T}}_\Phi \mid \Phi\in\mathbf\Phi(\mathbb{R}^d,\mathbb{K},N)_Q\right\} \\
            &\qquad\mid \mathbf\Phi(\mathbb{R}^d,\mathbb{K},N)_Q\subseteq\mathbf\Phi(\mathbb{R}^d,\mathbb{K},N)_P \\
            &\qquad\mid A\subseteq B \ \Rightarrow \ \{f(x) \mid x\in A\}\subseteq\{f(x) \mid x\in B\} \\
            &\subseteq \left\{\braket{\hat{T}}_\Phi \mid \Phi\in\mathbf\Phi(\mathbb{R}^d,\mathbb{K},N)_P\right\} \\
            &= \mathcal T(\mathbb{R}^d,\mathbb{K},N)_P
        \end{aligned}
    $$
    
    $$
        \begin{aligned}
            T(\mathbb{R}^d,\mathbb{K},N)_Q &= \inf\mathcal T(\mathbb{R}^d,\mathbb{K},N)_Q\cup\{\infty\} \\
            &\qquad\mid \mathcal T(\mathbb{R}^d,\mathbb{K},N)_Q\subseteq\mathcal T(\mathbb{R}^d,\mathbb{K},N)_P \\
            &\qquad\mid A\subseteq B\subseteq\mathbb{R}\cup\{\pm\infty\} \ \Rightarrow \ \inf A\cup\{\infty\}\geq\inf B\cup\{\infty\} \\
            &\geq \inf\mathcal T(\mathbb{R}^d,\mathbb{K},N)_P\cup\{\infty\} \\
            &= T(\mathbb{R}^d,\mathbb{K},N)_P
        \end{aligned}
    $$

## Ranges

$$
    \begin{aligned}
        \mathbf{\Phi}(\mathbb{R}^d, \mathbb{R}, N)_P &\subseteq \mathbf{\Phi}(\mathbb{R}^d, \mathbb{C}, N)_P \\
        \mathcal{T}(\mathbb{R}^d, \mathbb{R}, N)_P &\subseteq \mathcal{T}(\mathbb{R}^d, \mathbb{C}, N)_P \\
        T(\mathbb{R}^d, \mathbb{R}, N)_P &\geq T(\mathbb{R}^d, \mathbb{C}, N)_P
    \end{aligned}
$$

??? note "Proof"

    $$
        \begin{aligned}
            \mathbf\Phi(\mathbb{R}^d, \mathbb{R}, N) &= \{\{\phi_k\}_{k=1}^N\mid\phi_k\in L^2(\mathbb{R}^d, \mathbb{R})\} \\
            &\qquad\mid L^2(\mathbb{R}^d, \mathbb{R})\subseteq L^2(\mathbb{R}^d, \mathbb{C}) \\
            &\qquad\mid A\subseteq B \ \Rightarrow \ \{f(x) \mid x\in A\}\subseteq\{f(x) \mid x\in B\} \\
            &\subseteq \{\{\phi_k\}_{k=1}^N\mid\phi_k\in L^2(\mathbb{R}^d, \mathbb{C})\} \\
            &= \mathbf\Phi(\mathbb{R}^d, \mathbb{C}, N) \\
            \mathbf\Phi(\mathbb{R}^d, \mathbb{R}, N)_P &= \left\{\Phi\in\mathbf\Phi(\mathbb{R}^d,\mathbb{R},N) \mid P(\Phi)\right\} \\
            &\qquad\mid \mathbf\Phi(\mathbb{R}^d, \mathbb{R}, N)\subseteq\mathbf\Phi(\mathbb{R}^d, \mathbb{C}, N) \\
            &\qquad\mid A\subseteq B \ \Rightarrow \ \{x\in A \mid P(x)\}\subseteq\{x\in B \mid P(x)\} \\
            &\subseteq \left\{\Phi\in\mathbf\Phi(\mathbb{R}^d, \mathbb{C}, N) \mid P(\Phi)\right\} \\
            &= \mathbf\Phi(\mathbb{R}^d, \mathbb{C}, N)_P
        \end{aligned}
    $$
    
    $$
        \begin{aligned}
            \mathcal{T}(\mathbb{R}^d, \mathbb{R}, N)_P &= \left\{\braket{\hat{T}}_\Phi \mid \Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{R}, N)_P\right\} \\
            &\qquad\mid \mathbf{\Phi}(\mathbb{R}^d, \mathbb{R}, N)_P \subseteq \mathbf{\Phi}(\mathbb{R}^d, \mathbb{C}, N)_P \\
            &\qquad\mid A\subseteq B \ \Rightarrow \ \{f(x)\mid x\in A\}\subseteq\{f(x)\mid x\in B\} \\
            &\subseteq \left\{\braket{\hat{T}}_\Phi \mid \Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{C}, N)_P\right\} \\
            &= \mathcal{T}(\mathbb{R}^d, \mathbb{C}, N)_P
        \end{aligned}
    $$
    
    $$
        \begin{aligned}
            T(\mathbb{R}^d, \mathbb{R}, N)_P &= \inf\mathcal{T}(\mathbb{R}^d, \mathbb{R}, N)_P\cup\{\infty\} \\
            &\qquad\mid \mathcal{T}(\mathbb{R}^d, \mathbb{R}, N)_P \subseteq \mathcal{T}(\mathbb{R}^d, \mathbb{C}, N)_P \\
            &\qquad\mid A\subseteq B\subseteq\mathbb{R}\cup\{\pm\infty\} \ \Rightarrow \ \inf A\cup\{\infty\}\geq\inf B\cup\{\infty\} \\
            &\geq \inf\mathcal{T}(\mathbb{R}^d, \mathbb{C}, N)_P\cup\{\infty\} \\
            &= T(\mathbb{R}^d, \mathbb{C}, N)_P
        \end{aligned}
    $$

## Emptiness

$$
    \begin{aligned}
        \braket{\hat{T}}_{\{\}} &= 0 \\
        \mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, 0) &= \left\{\{\}\right\} \\
        \mathcal{T}(\mathbb{R}^d, \mathbb{K}, 0) &= \{0\} \\
        T(\mathbb{R}^d, \mathbb{K}, 0) &= 0
    \end{aligned}
$$

??? note "Proof"

    $$
        \braket{\hat{T}}_{\{\}} = \sum_{\phi\in\{\}}\braket{\hat{T}}_\phi = 0
    $$
    
    $$
        \mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, 0) = \left\{\Phi=\left\{\right\} \mid \phi_k\in L^2(\mathbb{R}^d, \mathbb{K})\right\} = \left\{\{\}\right\}
    $$
    
    $$
        \mathcal{T}(\mathbb{R}^d, \mathbb{K}, 0) = \left\{\braket{\hat{T}}_\Phi \mid \Phi\in\left\{\{\}\right\}\right\} = \left\{\braket{\hat{T}}_{\{\}}\right\} = \{0\}
    $$
    
    $$
        T(\mathbb{R}^d, \mathbb{K}, 0) = \inf\mathcal{T}(\mathbb{R}^d, \mathbb{K}, 0)\cup\{\infty\} = \inf\{0\}\cup\{\infty\} = 0
    $$

## First result

!!! tip "Result"

    $$
        \begin{aligned}
            \mathcal{T}(\mathbb{R}^d, \mathbb{K}, N) &= \begin{cases}
                [0, \infty] & N\in\mathbb{N}^+ \\
                \{0\} & N=0
            \end{cases} \\
            T(\mathbb{R}^d, \mathbb{K}, N) &= 0
        \end{aligned}
    $$

??? note "Proof"

    For $N=0$ see subsection [Emptiness](#emptiness). Further for $N\in\mathbb{N}^+$:
    
    $$
        [0, \infty] \subseteq \mathcal{T}(\mathbb{R}^d, \mathbb{R}, N) \subseteq \mathcal{T}(\mathbb{R}^d, \mathbb{C}, N) \subseteq [0, \infty]
    $$
    
    - $[0, \infty] \subseteq \mathcal{T}(\mathbb{R}^d, \mathbb{R}, N)$
    
        $$
            \begin{aligned}
                \Phi &\overset{!}{=} \{\phi, 0, \dots, 0\} \\
                \braket{\hat{T}}_\Phi &= \braket{\hat{T}}_\phi
            \end{aligned}
        $$
        
        - $[0, \infty[\subseteq\mathcal{T}(\mathbb{R}^d, \mathbb{R}, N)$:
        
            $$
                \begin{aligned}
                    \phi(x) &\overset{!}{=} ce^{-\frac{\|x\|_2^2}{2}} \quad c\in\mathbb{R} \\
                    \braket{\hat{T}}_\Phi &= c^2\braket{\hat{T}}_{e^{-\frac{\|\,\cdot\,\|_2^2}{2}}} \\
                    &= c^2\frac{d\sqrt{\pi}^d}{4}
                \end{aligned}
            $$
            
            which runs through all of $[0, \infty[$ as $c$ runs through $\mathbb{R}$.
        
        - $\infty\in\mathcal{T}(\mathbb{R}^d, \mathbb{R}, N)$:
        
            $$
                \begin{aligned}
                    \phi &= 1_{[\pm1/2]^d} \\
                    \braket{\hat{T}}_\Phi &= \infty
                \end{aligned}
            $$
    
    - $\mathcal{T}(\mathbb{R}^d, \mathbb{R}, N) \subseteq \mathcal{T}(\mathbb{R}^d, \mathbb{C}, N)$
    
        See subsection [Ranges](#ranges).
    
    - $\mathcal{T}(\mathbb{R}^d, \mathbb{C}, N) \subseteq [0, \infty]$
    
        See subsection [Kinetic energy](#kinetic-energy).
    
    and
    
    $$
        \begin{aligned}
            T(\mathbb{R}^d, \mathbb{K}, N) &= \inf\mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)\cup\{\infty\} \\
            &= \inf\begin{cases}
                [0, \infty] & N\in\mathbb{N}^+ \\
                \{0\} & N=0
            \end{cases}\cup\{\infty\} \\
            &= \inf\begin{cases}
                [0, \infty] & N\in\mathbb{N}^+ \\
                \{0, \infty\} & N=0
            \end{cases} \\
            &= 0
        \end{aligned}
    $$

## Zero density

$$
    \begin{aligned}
        \braket{\hat{T}}_0 = \braket{\hat{T}}_{\{0\}^N} &= 0 \\
        \mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[0] &= \left\{\{0\}^N\right\} \\
        \mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)[0] &= \left\{0\right\} \\
        T(\mathbb{R}^d, \mathbb{K}, N)[0] &= 0
    \end{aligned}
$$

??? note "Proof"

    $$
        \begin{aligned}
            \braket{\hat{T}}_0 &= \frac{1}{2}\int_{\mathbb{R}^d}\|k\mathcal{F}[0](k)\|_2^2\,\mathrm{d}^dk &&\mid \mathcal{F}[0]=0 \\
            &= \frac{1}{2}\int_{\mathbb{R}^d}0\,\mathrm{d}^dk \\
            &= 0 \\
            \braket{\hat{T}}_{\{0\}^N} &= \sum_{\phi\in\{0\}^N}\braket{\hat{T}}_\phi &&\mid \braket{\hat{T}}_0=0 \\
            &= \sum_{\phi\in\{0\}^N}0 \\
            &= 0
        \end{aligned}
    $$
    
    $$
        \begin{aligned}
            &\mathbf\Phi(\mathbb{R}^d,\mathbb{K},N)[0] &&\mid \mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n]=\left\{\Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N) \mid D(\Phi)=n\right\} \\
            &= \left\{\Phi\in\mathbf\Phi(\mathbb{R}^d,\mathbb{K},N) \mid D(\Phi)=0\right\} &&\mid D(\Phi)=\sum_{\phi\in\Phi}|\phi|^2 \\
            &= \left\{\Phi\in\mathbf\Phi(\mathbb{R}^d,\mathbb{K},N) \mid \sum_{\phi\in\Phi}|\phi|^2=0\right\} &&\mid \sum_{\phi\in\Phi}|\phi|^2=0 \ \overset{|\phi|^2\geq0}{\Leftrightarrow} \ |\phi|^2=0 \ \forall \phi\in\Phi \\
            &= \left\{\Phi\in\mathbf\Phi(\mathbb{R}^d,\mathbb{K},N) \mid |\phi|^2=0 \ \forall\phi\in\Phi\right\} &&\mid |\phi|^2=0 \ \Leftrightarrow \ \phi=0 \\
            &= \left\{\Phi\in\mathbf\Phi(\mathbb{R}^d,\mathbb{K},N) \mid \phi=0 \ \forall\phi\in\Phi\right\} &&\mid \Phi=\{\phi_k\}_{k=1}^N \\
            &= \left\{\{0\}^N\right\}
        \end{aligned}
    $$
    
    $$
        \begin{aligned}
            &\mathcal T(\mathbb{R}^d,\mathbb{K},N)[0] &&\mid \mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)[n]=\left\{\braket{\hat{T}}_\Phi \mid \Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n]\right\} \\
            &= \left\{\braket{\hat{T}}_\Phi \mid \Phi\in\mathbf\Phi(\mathbb{R}^d,\mathbb{K},N)[0]\right\} &&\mid \mathbf\Phi(\mathbb{R}^d,\mathbb{K},N)[0]=\left\{\{0\}^N\right\} \\
            &= \left\{\braket{\hat{T}}_{\{0\}^N}\right\} &&\mid \braket{\hat{T}}_\Phi=\sum_{\phi\in\Phi}\braket{\hat{T}}_\phi \\
            &= \left\{N\braket{\hat{T}}_0\right\} &&\mid \braket{\hat{T}}_\phi=\frac12\int_{\mathbb{R}^d}\|k\mathcal{F}[\phi](k)\|_2^2\,\mathrm d^dk \\
            &= \left\{\frac N2\int_{\mathbb{R}^d}\|k\mathcal{F}[0](k)\|_2^2\,\mathrm d^dk\right\} &&\mid \mathcal{F}[0]=0 \\
            &= \left\{\frac N2\int_{\mathbb{R}^d}0\,\mathrm d^dk\right\} \\
            &= \{0\}
        \end{aligned}
    $$
    
    $$
        \begin{aligned}
            &T(\mathbb{R}^d,\mathbb{K},N)[0] &&\mid T(\mathbb{R}^d, \mathbb{K}, N)[n]=\inf\mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)[n]\cup\{\infty\} \\
            &= \inf\mathcal T(\mathbb{R}^d,\mathbb{K},N)[0]\cup\{\infty\} &&\mid \mathcal T(\mathbb{R}^d,\mathbb{K},N)[0]=\{0\} \\
            &= \inf\{0,\infty\} \\
            &= 0
        \end{aligned}
    $$

## Density & orthonormality

$$
    \begin{aligned}
        \Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)_\perp \ &\Rightarrow \ \|D(\Phi)\|_{L^1(\mathbb{R}^d, \mathbb{R}_0^+)}=N \\
        \\
        \|n\|_{L^1(\mathbb{R}^d, \mathbb{R}_0^+)}\neq N \ &\Rightarrow \ \begin{aligned}
            \mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp &= \{\} \\
            \mathcal{T}(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp &= \{\} \\
            T(\mathbb{R}^d, \mathbb{K}, N)[n]_\perp &= \infty
        \end{aligned}
    \end{aligned}
$$

??? note "Proof"

    $$
        \begin{aligned}
            \|D(\Phi)\|_{L^1(\mathbb{R}^d, \mathbb{R}_0^+)} &= \int_{\mathbb{R}^d}D(\Phi)(x)\,\mathrm{d}^dx &&\mid D(\Phi)=\sum_{\phi\in\Phi}|\phi|^2 \\
            &= \int_{\mathbb{R}^d}\sum_{\phi\in\Phi}|\phi(x)|^2\,\mathrm{d}^dx &&\mid |\Phi|<\infty \\
            &= \sum_{\phi\in\Phi}\int_{\mathbb{R}^d}|\phi(x)|^2\,\mathrm{d}^dx \\
            &= \sum_{\phi\in\Phi}\|\phi\|_{L^2(\mathbb{R}^d, \mathbb{K})}^2 &&\mid \Phi\in\mathbf{\Phi}(\mathbb{R}^d, \mathbb{K}, N)_\perp \ \Rightarrow \ \|\phi\|_{L^2(\mathbb{R}^d, \mathbb{K})}=1 \ \forall\phi\in\Phi \\
            &= \sum_{\phi\in\Phi}1 \\
            &= |\Phi| &&\mid |\Phi|=N \\
            &= N
        \end{aligned}
    $$
    
    $$
        \begin{aligned}
            &\mathbf\Phi(\mathbb{R}^d,\mathbb K,N)[n]_\perp &&\mid \mathbf\Phi(\mathbb{R}^d,\mathbb K,N)_P=\left\{\Phi\in\mathbf\Phi(\mathbb{R}^d,\mathbb K,N)\mid\bigwedge_{p\in P}p(\Phi)\right\} \\
            &= \left\{\Phi\in\mathbf\Phi(\mathbb{R}^d,\mathbb K,N)\mid D(\Phi)=n\land P_\perp(\Phi)\right\} &&\mid P_\perp(\Phi)\ \Rightarrow\ \|D(\Phi)\|_{L^1(\mathbb{R}^d,\mathbb R_0^+)}=N \\
            &\subseteq\left\{\Phi\in\mathbf\Phi(\mathbb{R}^d,\mathbb K,N)\mid D(\Phi)=n\land\|D(\Phi)\|_{L^1(\mathbb{R}^d,\mathbb R_0^+)}=N\right\} &&\mid D(\Phi)=n \\
            &= \left\{\Phi\in\mathbf\Phi(\mathbb{R}^d,\mathbb K,N)\mid D(\Phi)=n\land\|n\|_{L^1(\mathbb{R}^d,\mathbb R_0^+)}=N\right\}&&\mid\|n\|_{L^1(\mathbb{R}^d,\mathbb R_0^+)}\neq N \\
            &= \left\{\Phi\in\mathbf\Phi(\mathbb{R}^d,\mathbb K,N)\mid D(\Phi)=n\land\text{false}\right\} \\
            &= \{\} \\
            &\Rightarrow \ \mathbf\Phi(\mathbb{R}^d,\mathbb K,N)[n]_\perp=\{\}
        \end{aligned}
    $$
    
    $$
        \begin{aligned}
            &\mathcal T(\mathbb{R}^d,\mathbb K,N)[n]_\perp &&\mid \mathcal T(\mathbb{R}^d,\mathbb K,N)_P=\left\{\braket{\hat{T}}_\Phi\mid\Phi\in\mathbf\Phi(\mathbb{R}^d,\mathbb K,N)_P\right\} \\
            &= \left\{\braket{\hat{T}}_\Phi\mid\Phi\in\mathbf\Phi(\mathbb{R}^d,\mathbb K,N)[n]_\perp\right\} &&\mid \mathbf\Phi(\mathbb{R}^d,\mathbb K,N)[n]_\perp=\{\} \\
            &= \left\{\braket{\hat{T}}_\Phi\mid\Phi\in\{\}\right\} \\
            &= \{\}
        \end{aligned}
    $$
    
    $$
        \begin{aligned}
            &T(\mathbb{R}^d,\mathbb K,N)[n]_\perp &&\mid T(\mathbb{R}^d,\mathbb K,N)_P=\inf\mathcal T(\mathbb{R}^d,\mathbb K,N)_P\cup\{\infty\} \\
            &= \inf\mathcal T(\mathbb{R}^d,\mathbb K,N)[n]_\perp\cup\{\infty\} &&\mid \mathcal T(\mathbb{R}^d,\mathbb K,N)[n]_\perp=\{\} \\
            &= \inf\{\}\cup\{\infty\} \\
            &= \inf\{\infty\} \\
            &= \infty
        \end{aligned}
    $$
