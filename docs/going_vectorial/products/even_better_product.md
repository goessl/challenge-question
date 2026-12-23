# Even Better Product

The product from the [last site](series_representation_where_there_shouldnt_be_one.md) has two blemishes: the leftover $h_0$ in front, and coefficients with long tails that grow exponentially with the degree ([Notebook](stability.ipynb)). But

$$
    e^{-\frac{x^2}{2}}e^{-\frac{x^2}{2}} = e^{-x^2} = e^{-\frac{(\sqrt{2}x)^2}{2}}
$$

is already the Gaussian of $h_j(\sqrt{2}x)$. So no $h_0$ is needed, we just have to bring the polynomials to $\sqrt{2}x$ as well.

## Products of Hermite polynomials

From [Wikipedia - Hermite polynomials - Recurrence relation](https://en.wikipedia.org/wiki/Hermite_polynomials#Recurrence_relation) we know the multiplication theorem

$$
    \begin{aligned}
        H_j(\gamma x) &= \sum_{k=0}^{\lfloor\frac{j}{2}\rfloor}\gamma^{j-2k}(\gamma^2-1)^k\frac{j!}{k!(j-2k)!}H_{j-2k}(x) &&\mid \gamma\overset{!}{=}\frac{1}{\sqrt{2}}, \ x\to\sqrt{2}x \\
        H_j\left(\frac{\sqrt{2}}{\sqrt{2}}x\right) &= \sum_{k=0}^{\lfloor\frac{j}{2}\rfloor}\frac{1}{\sqrt{2}^{j-2k}}\left(\frac{1}{\sqrt{2}^2}-1\right)^k\frac{j!}{k!(j-2k)!}H_{j-2k}(\sqrt{2}x) \\
        H_j(x) &= \sum_{k=0}^{\lfloor\frac{j}{2}\rfloor}\frac{2^k}{\sqrt{2}^j}\frac{(-1)^k}{2^k}\frac{j!}{k!(j-2k)!}H_{j-2k}(\sqrt{2}x) \\
        &= \frac{1}{\sqrt{2}^j}\sum_{k=0}^{\lfloor\frac{j}{2}\rfloor}(-1)^k\frac{j!}{k!(j-2k)!}H_{j-2k}(\sqrt{2}x) \ .
    \end{aligned}
$$

Therefore we have

$$
    \begin{aligned}
        &H_i(x)H_j(x) \\
        &\qquad\mid H_iH_j=\sum_{k=0}^{\min\{i,j\}}2^kk!\binom{i}{k}\binom{j}{k}H_{i+j-2k} \\
        &= \sum_{k=0}^{\min\{i,j\}}2^kk!\binom{i}{k}\binom{j}{k}H_{i+j-2k}(x) \\
        &\qquad\mid H_j(x)=\frac{1}{\sqrt{2}^j}\sum_{l=0}^{\lfloor\frac{j}{2}\rfloor}(-1)^l\frac{j!}{l!(j-2l)!}H_{j-2l}(\sqrt{2}x) \\
        &= \sum_{k=0}^{\min\{i,j\}}\frac{2^kk!}{\sqrt{2}^{i+j-2k}}\binom{i}{k}\binom{j}{k}\sum_{l=0}^{\lfloor\frac{i+j}{2}\rfloor-k}(-1)^l\frac{(i+j-2k)!}{l!(i+j-2k-2l)!}H_{i+j-2k-2l}(\sqrt{2}x) \\
        &\qquad\mid \frac{2^k}{\sqrt{2}^{-2k}}=4^k \\
        &= \frac{1}{\sqrt{2}^{i+j}}\sum_{k=0}^{\min\{i,j\}}\sum_{l=0}^{\lfloor\frac{i+j}{2}\rfloor-k}(-1)^l4^kk!\binom{i}{k}\binom{j}{k}\frac{(i+j-2k)!}{l!(i+j-2k-2l)!}H_{i+j-2k-2l}(\sqrt{2}x) \\
        &\qquad\mid k\to l, \ l\to k-l \\
        &= \frac{1}{\sqrt{2}^{i+j}}\sum_{k=0}^{\lfloor\frac{i+j}{2}\rfloor}\sum_{l=0}^{\min\{i,j,k\}}(-1)^{k-l}4^ll!\binom{i}{l}\binom{j}{l}\frac{(i+j-2l)!}{(k-l)!(i+j-2k)!}H_{i+j-2k}(\sqrt{2}x) \\
        &\qquad\mid \binom{j}{l}=\frac{j!}{l!(j-l)!} \\
        &= \frac{1}{\sqrt{2}^{i+j}}\sum_{k=0}^{\lfloor\frac{i+j}{2}\rfloor}\frac{(-1)^ki!j!}{(i+j-2k)!}\sum_{l=0}^{\min\{i,j,k\}}(-4)^l\frac{(i+j-2l)!}{l!(k-l)!(i-l)!(j-l)!}H_{i+j-2k}(\sqrt{2}x) \\
        &\qquad\mid \cdot1=\frac{k!}{k!} \\
        &= \frac{1}{\sqrt{2}^{i+j}}\sum_{k=0}^{\lfloor\frac{i+j}{2}\rfloor}\frac{(-1)^ki!j!}{k!(i+j-2k)!}\sum_{l=0}^{\min\{i,j,k\}}(-4)^l\binom{k}{l}\binom{i+j-2l}{i-l}H_{i+j-2k}(\sqrt{2}x) \\
        &\qquad\mid b_{ijk}\overset{!}{=}\sum_{l=0}^{\min\{i,j,k\}}(-4)^l\binom{k}{l}\binom{i+j-2l}{i-l} \\
        &= \frac{1}{\sqrt{2}^{i+j}}\sum_{k=0}^{\lfloor\frac{i+j}{2}\rfloor}\frac{(-1)^ki!j!}{k!(i+j-2k)!}b_{ijk}H_{i+j-2k}(\sqrt{2}x) \qquad b_{ijk}\in\mathbb{Z}
    \end{aligned}
$$

## Products of Hermite functions

Further for Hermite functions:

$$
    \begin{aligned}
        &h_i(x)h_j(x) &&\mid h_j(x)=\frac{e^{-\frac{x^2}{2}}}{\sqrt{2^jj!\sqrt{\pi}}}H_j(x) \\
        &= \frac{e^{-x^2}}{\sqrt{2^{i+j}i!j!\pi}}H_i(x)H_j(x) &&\mid H_iH_j=\frac{1}{\sqrt{2}^{i+j}}\cdots \\
        &= \frac{e^{-x^2}}{2^{i+j}\sqrt{i!j!\pi}}\sum_{k=0}^{\lfloor\frac{i+j}{2}\rfloor}\frac{(-1)^ki!j!}{k!(i+j-2k)!}b_{ijk}H_{i+j-2k}(\sqrt{2}x) &&\mid h_j(\sqrt{2}x)=\frac{e^{-x^2}}{\sqrt{2^jj!\sqrt{\pi}}}H_j(\sqrt{2}x) \\
        &= \frac{1}{\sqrt[4]{\pi}}\sum_{k=0}^{\lfloor\frac{i+j}{2}\rfloor}\frac{(-1)^k}{2^kk!}\sqrt{\frac{i!j!}{2^{i+j}(i+j-2k)!}}\,b_{ijk}h_{i+j-2k}(\sqrt{2}x)
    \end{aligned}
$$

## Products of Hermite function series

Further for Hermite function series:

$$
    \begin{aligned}
        &f(x)g(x) &&\mid f=\sum_if_ih_i, \ g=\sum_jg_jh_j \\
        &= \sum_if_ih_i(x)\sum_jg_jh_j(x) \\
        &= \sum_{ij}f_ig_jh_i(x)h_j(x) &&\mid h_i(x)h_j(x)=\frac{1}{\sqrt[4]{\pi}}\cdots \\
        &= \frac{1}{\sqrt[4]{\pi}}\sum_{ij}f_ig_j\sum_{k=0}^{\lfloor\frac{i+j}{2}\rfloor}\frac{(-1)^k}{2^kk!}\sqrt{\frac{i!j!}{2^{i+j}(i+j-2k)!}}\,b_{ijk}h_{i+j-2k}(\sqrt{2}x)
    \end{aligned}
$$

So for two Hermite function series $f$ & $g$ we can write $\sqrt[4]{\pi}fg$ as a Hermite function series in $\sqrt{2}x$.

```python
from sympy import *
from math import factorial, comb

def hermfpmul2(f, g):
    r"""Return $m$, such that $\sum_jm_jh_j(\sqrt{2}x)=\sqrt[4]{\pi}f(x)g(x)$.
    
    $f$, $g$ & $m$ are sequences of coefficients
    representing Hermite function series.
    """
    r = [0] * (len(f)+len(g)-1)
    for i, fi in enumerate(f):
        for j, gj in enumerate(g):
            for k in range((i+j)//2+1):
                b = sum((-4)**l * comb(k, l)*comb(i+j-2*l, i-l)
                        for l in range(min(i, j, k)+1))
                r[i+j-2*k] += fi * gj \
                        * (-1)**k * b / Integer(2**k*factorial(k)) \
                        * sqrt(Rational(factorial(i)*factorial(j),
                                        2**(i+j)*factorial(i+j-2*k)))
    return tuple(r)
```

The $h_j(\sqrt{2}x)$ are orthogonal, the $h_0(x)h_j(x)$ weren't. So the coefficients can only be large if the product itself is large, and the long tails are gone ([Notebook](stability.ipynb)).
