# Splitting

A density *splits* if two of its [candidates](root_flipping.md#solution) pass the [Pauli Test](pauli_test.md) with different kinetic energies. When does that happen?

## Condition

Two candidates with the same density differ only by flipped zeros. Put the flipped ones into $q$ and all others into $p$ (up to normalisation):

$$
    r = e^{-\frac{x^2}{2}}pq \qquad \tilde{r} = e^{-\frac{x^2}{2}}pq^* \qquad q=q_1+iq_2
$$

Both have to pass, so the sum and the difference of both tests have to vanish:

$$
    \begin{aligned}
        0 &\overset{!}{=} \int_\mathbb{R}r(x)^2\,\mathrm{d}x\pm\int_\mathbb{R}\tilde{r}(x)^2\,\mathrm{d}x &&\mid w(x)\overset{!}{=}e^{-x^2}p(x)^2 \\
        &= \int_\mathbb{R}w(x)\left(q(x)^2\pm q^*(x)^2\right)\,\mathrm{d}x &&\mid q^2+q^{*2}=2\left(q_1^2-q_2^2\right), \ q^2-q^{*2}=4iq_1q_2
    \end{aligned}
$$

!!! tip "Splitting"

    $$
        \int_\mathbb{R}w(x)q_1(x)^2\,\mathrm{d}x = \int_\mathbb{R}w(x)q_2(x)^2\,\mathrm{d}x \qquad \int_\mathbb{R}w(x)q_1(x)q_2(x)\,\mathrm{d}x = 0 \qquad w(x)=e^{-x^2}p(x)^2
    $$

$w$ is complex, so these are four real equations. (For real $p$ or $q$ the flip only conjugates $r$, or does nothing. That's the same ensemble and doesn't count.)

The angles of $r$ and $\tilde{r}$ are $\alpha_p\pm\alpha_q$. With the [kinetic energy](kinetic_energy.md#to-understand) we get

$$
    \begin{aligned}
        &T-\tilde{T} &&\mid T=T_W[n]+\frac{1}{2}\int_\mathbb{R}n\alpha'^2 \\
        &= \frac{1}{2}\int_\mathbb{R}n(x)\left(\left(\alpha_p'(x)+\alpha_q'(x)\right)^2-\left(\alpha_p'(x)-\alpha_q'(x)\right)^2\right)\,\mathrm{d}x \\
        &= 2\int_\mathbb{R}n(x)\alpha_p'(x)\alpha_q'(x)\,\mathrm{d}x
    \end{aligned}
$$

and the density splits if this isn't zero.

## One flipped zero

For a single flipped zero $a+ib$ we have $q_1=x-a$ and $q_2=-b$, and the condition can be solved:

$$
    a = \frac{\int_\mathbb{R}xw(x)\,\mathrm{d}x}{\int_\mathbb{R}w(x)\,\mathrm{d}x} \qquad b^2 = \frac{\int_\mathbb{R}(x-a)^2w(x)\,\mathrm{d}x}{\int_\mathbb{R}w(x)\,\mathrm{d}x}
$$

These are the mean and the variance of the complex weight $w$. So both candidates pass if both are real and the variance is positive.

## Degree 2

**Never splits.** One zero is flipped, the other one $\zeta\notin\mathbb{R}$ stays. $p=x-\zeta$ and

$$
    \int_\mathbb{R}w=\sqrt{\pi}\left(\zeta^2+\frac{1}{2}\right) \qquad \int_\mathbb{R}xw=-\sqrt{\pi}\zeta \qquad \int_\mathbb{R}x^2w=\sqrt{\pi}\left(\frac{\zeta^2}{2}+\frac{3}{4}\right)
$$

- If $\int w=0$, the condition also needs $\int xw=0$. But $\zeta\neq0$.
- Otherwise the mean $a=-\frac{\zeta}{\zeta^2+\frac{1}{2}}$ has to be real, and with it $-\frac{1}{a}=\zeta+\frac{1}{2\zeta}$. For $\zeta\notin\mathbb{R}$ this means $|\zeta|^2=\frac{1}{2}$.
- $a^2+b^2=\frac{\int x^2w}{\int w}=\frac{1}{2}+\frac{1}{2\zeta^2+1}$ has to be real as well, so $\zeta^2=-\frac{1}{2}$. But then $\int w=0$.

(If $\zeta\in\mathbb{R}$, the flip only conjugates $r$, which is the same ensemble.)

## Degree 3

Flipping two of three zeros is the same as flipping the third one. So every splitting is a single flipped zero. One family is

$$
    r = e^{-\frac{x^2}{2}}(x-ib)\left(x^2-i\tau x-\frac{3}{2}\right) \qquad b^2=\frac{3(1-\tau^2)}{2(3-\tau^2)} \qquad 0<\tau<1 \ \text{or} \ \tau>\sqrt{3}
$$

with

$$
    T-\tilde{T} = \frac{16b\tau(\tau^2-3)}{3(\tau^4-3)} \leq \frac{4\sqrt{2}}{3} \ .
$$

The maximum is at $\tau^2=3\pm\sqrt{6}$. These are the [parity symmetric pairs](../degree_3/t_splitting.md#parity-symmetric-pairs), with the same largest gap.

## Higher degrees

Every candidate that passes costs two real equations, and the $D$ zeros have $2D$ real parameters. So densities with $K$ passing candidates should have

$$
    2D-2K
$$

dimensions. Splitting stays rare, but there is room for up to $K=D$ ensembles. And they exist:

| $D$ | Different kinetic energies | Example |
|---|---|---|
| 3 | 2, [proven maximum](../degree_3/t_splitting.md#at-most-two) | $0.771, \ 2.511$ |
| 4 | 4 | $0.892, \ 1.407, \ 1.798, \ 2.054$ |
| 5 | 5 | $1.144, \ 1.472, \ 1.974, \ 3.004, \ 3.940$ |
| 6 | 6 | $1.630, \ 1.940, \ 2.766, \ 3.082, \ 4.842, \ 5.515$ |

The ones of degree 4 to 6 were found by solving the $2D$ equations numerically, and confirmed with 50 digits. The one of degree 4, with `flips` from [Algorithm](algorithm.md):

```python
z = np.array([-1.0640241531+0.6137500343j, -0.5581014014+2.5969825921j,
              +0.5059071871-0.5063310512j, +1.5747753555-1.0960503369j])
u, A, T = flips(z)
print(T[np.abs(A)<1e-8]) #four different kinetic energies, one density
```

!!! question "Maximum"

    A random search found no density with more than $D$ kinetic energies. But the counting is no proof, and degree 3 shows that it isn't always reached.
