# The Solution

Let

$$
    \varphi_1, \varphi_2 \in L^2(\mathbb{R}, \mathbb{R}) \qquad \varphi_1\perp\varphi_2
$$

be hidden and only

$$
    n = |\varphi_1|^2 + |\varphi_2|^2 \in L^1(\mathbb{R}, \mathbb{R}_0^+)
$$

be known.

A helper function can be introduced

$$
    r = \varphi_1 + i\varphi_2
$$

that has encodes the properties as

$$
    n=|r|^2 \qquad r^*\perp r
$$

??? "Proof"

    $$
        \begin{aligned}
            |r|^2 &= |\varphi_1+i\varphi_2|^2 \\
            &= |\varphi_1|^2+|\varphi_2|^2 \\
            \braket{r^*|r} &= \braket{(\varphi_1+i\varphi_2)^*|\varphi_1+i\varphi_2} \\
            &= \braket{\varphi_1-i\varphi_2|\varphi_1+i\varphi_2} \\
            &= \braket{\varphi_1|\varphi_1}+\braket{\varphi_1|i\varphi_2}+\braket{-i\varphi_2|\varphi_1}+\braket{-i\varphi_2|i\varphi_2} \\
            &= \braket{\varphi_1|\varphi_1}+i\braket{\varphi_1|\varphi_2}+i\braket{\varphi_2|\varphi_1}+(+i)i\braket{\varphi_2|\varphi_2} \\
            &= 1+i\braket{\varphi_1|\varphi_2}+i\braket{\varphi_1|\varphi_2}-1 \\
            &= 0
        \end{aligned}
    $$

Because $\varphi_1$ & $\varphi_2$ must be able to be written as a Hermite function series

$$
    \begin{aligned}
        \varphi_1(x) &= e^{-\frac{x^2}{2}}p_1(x) \\
        \varphi_2(x) &= e^{-\frac{x^2}{2}}p_2(x)
    \end{aligned} \qquad p_1, p_2\in\mathbb{R}[x]
$$

$r$ must have the same form

$$
    r(x) = e^{-\frac{x^2}{2}}p(x) \qquad p\in\mathbb{C}[x]
$$

and

$$
    \begin{aligned}
        n(x) &= |r(x)|^2 \\
        &= e^{-x^2}|p(x)|^2 \\
        &= e^{-x^2}\left|\prod_j(x-x_j)\right|^2 \\
        &= e^{-x^2}\prod_j(x-x_j)(x-x_j^*)
    \end{aligned}
$$

So the polynomial part of $n$ ($n(x)/e^{-x^2}$) is a polynomial whose roots are all conjugate pairs. Therfore there are only $2^D$ possible candidates.
