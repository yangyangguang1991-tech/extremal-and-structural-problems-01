# A quadratic upper bound for the imaginary increment

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Question 007 · First edition

[Main article](paper.md) · [Covariance argument](covariance.md) · [Integer certificate](increment-check.py) · [Output](increment-check.txt)

## Claim and prior work

In the notation of A024 we propose
$$
K_p(y)\le\mathcal C_p\exp\{-0.0006(2-p)\min((\pi y)^2,1)\},
\qquad 1.974\le p\le2,\quad y\ge0 .
$$
Use the stronger coefficients on their own ranges in A024 and the covariance argument. This is a partial result for [Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57). [Ortega-Cerdà, Radchenko and Seip](https://arxiv.org/pdf/2612.21879#page=4) mention other exponents without giving the full list. We do not assert priority.

The proof uses the two representing kernels, exact derivative, directed integral enclosures, orthogonality and segment estimate of A024. The covariance identity is used at positive height. We repeat the changes of constants and give an independent integral estimate replacing the use of the fourth integral for the imaginary increment.

Write $a=\pi y$, $q=p/(p-1)=2+\tau$, $s=q-1$, $\epsilon=2-p=\tau/s$. Then $\tau<.0267$. Keep $k(x)=\operatorname{sinc}(\pi x)$, $G_a(x)=\operatorname{sinc}(\pi x+ia)$, $M(q,a)=\int|G_a|^q$, $m=S(2a)$, $I(p)=\int|k|^p$, $B=S(pa)^s$ and $N=I(p)^{-s}$. Here $\operatorname{sinc}(t)=\sin(t)/t$ with limiting value one. Let $H$ denote the real correcting kernel of A024.

## Uniform bounds

The enclosure $I''(1.97)<.874$ and the Hilbert derivative give $|I'(p)|<.446$, $1\le I(p)<1.012$ and $N>.987$. Hence $|N'|<.46$ and $(\log N)'',N''\ge-.701$ in the dual exponent. In particular $(\log N)''=-(\log I)''(p)/s^3$ and we keep the square $(.422/1.012)^2$. Interpolating with $I''(1.5)<13$ from the covariance argument gives
$$
 I''(1.948)\le(13^{11}\cdot .874^{224})^{1/235}<.992,
 \qquad I(1.948)<1.025.
$$
The second bound follows from Taylor's formula at two. The weights decrease pointwise as the real exponent increases.

## Heights at least .4

For $.4\le a\le.9$ write $h=4a$, $r=e^{-2a}$, and use $Z,L$ of the covariance argument. With $c=.038$ up to $.5$ and $c=-.044$ thereafter the cosine integral of A024 is at least $c$. The first harmonic and the centered second moment give
$$
 \operatorname{Var}_{\mu_2}Z\le
 \frac{(1+r^2).823-2rc+r^2/2}{1-r^2}
 -r^2L(h)-\left(\frac{r^2 L(h)}{1-r^2}\right)^2<.92 .
$$
The certificate subdivides at multiples of $.001$. For the positive numerator use the larger radius except in the subtracted term with positive $c$. Use the smaller denominator, then lower bounds for both subtractions from the covariance proof. The absolute mean is $L(h)/(e^h-1)<.43$ since $L(h)\le .578+\log h+1/h$. For example, use $1/h\le1/1.6$ and compare the derivatives of $.43(e^h-1)$ and $\log h$ from $1.6$ onwards. Since $Z\le\log(2.9)<1.07$, Jensen's bound on the tilted density yields $\operatorname{Var}_{\mu_q}Z\le .92 e^{1.5\tau}<.958$.

The positive difference of curvature terms in the two logarithms in A024 satisfies
$$
 \frac1{q^2s}-\frac{a^2}{s^3\sinh^2(pa)}
 =\frac{1-S(pa)^{-2}}{q^2s}>.04
$$
by $S(v)\ge1+v^2/6$. Therefore $\log(NB/M)\ge \tau(D(1.6)-(.958+.701-.04)\tau/2)\ge.0006\tau$. For $a\ge.9$ instead use the original centered bound $1.432^2$ before the tilt. With $D(3.6)$ in place of $D(1.6)$ and curvature loss $.701+1.432^2 e^{2.57\tau}$ the same conclusion holds.

## Smaller heights

For $0<a\le.4$ let $W=N(B-1)-M(q,a)+M(q,0)$. In the dual exponent, $W(2)=0$ and $W'(2)=mD(4a)>.154a^2$. Use 400 intervals of length $.001$, bounding $m$ from below at the left end by $1+2a^2/3$ and $D(4a)/a^2$ from below at the right end. The Euler-product inequalities of the covariance argument give
$$
 B\le1.12,\quad B-1\le.77a^2,\quad 0\le B'\le.044a^2,\quad B''\ge.26a^2.
$$
For $u=|G_a|^2-k^2$ and $w=(k^2+v)^{1/2}$ with $0<v<u$, retain the linear logarithm. The derivative identity gives
$$
 \iint\log w\le(-.922\cdot2/3+.044-.154)a^2<-.724a^2 .
$$
By $w\le1.027$, $\int u\le.70a^2$, $1+3\tau/2<1.041$ and the enclosure $I_2<2.606$, the same double-integral bound gives
$$
 W''/a^2\ge-.701\cdot.77-2\cdot.46\cdot.044+.987\cdot.26
             -1.041\cdot2.606-.001+.724>-2.32 .
$$
Thus $W\ge\tau a^2(.154-1.16\tau)$.

For the centered clipping estimate use the same threshold ten and center $.42$ as in A024. The tail mass coefficient is bounded by $2+1.012/.88<3.2$. With $\rho=1/2-\epsilon/p$ the square of the discarded norm is at most
$$
 \frac{3.2}{p^2}e^{-10p\rho}\left(\frac2{\rho^2}+\frac{2\epsilon}{p\rho^3}\right)<.022^2.
$$
For $u=-\log z$ set $m=\min(u,10)$ and $g(z)=ze^{\epsilon m}|m-.42|$, with $g(0)=0$. Splitting the exponential difference at $ze^{\epsilon m}$ gives the separate tail estimate above. The linear lower branch and the derivative on the upper branch show that $g$ has Lipschitz constant at most $10e^{10\epsilon}<13$. Its norm at $|k|$ is at most $(.992-.84\cdot.422+.42^2\cdot1.025)^{1/2}<.905$. Since $e^{.42\epsilon}<1.011$, orthogonal projection as in A024 gives
$$
 \|H\|_2\le\frac{.927\cdot1.011\epsilon}{\sqrt{1-(13\cdot1.011\cdot.026)^2}}\le\epsilon.
$$

## Integrating the optimized bound

Use the envelope $J=|k'(t)|+\min(.0068,.054/t)$ of A024 in the variable $t=\pi|x|$, where here $k(t)=\sin(t)/t$ and the prime is in $t$. Then $|\Im G_a|\le aJ$. For $|k|>0$ the exact maximization over $h\ge0$ gives
$$
 J^2\log(1+h/|k|)\le22h^2+J^2g(z),\quad
 z=\frac{\sqrt{1+J^2/(11|k|^2)}-1}2,\quad
 g(z)=\log(1+z)-\frac{z}{2(1+z)} .
$$
Indeed, with $v=h/|k|$ the maximum after subtraction is at $v(1+v)=J^2/(44|k|^2)$. The maximum increases with $J$ and decreases with $|k|$. We claim
$$
 \int_{\mathbb R} J^2 g(z)\,dx<.0485.
$$

Here are details of the certificate. Divide the positive half-line into half-periods using $|x|=i+r/2$ or $i+1-r/2$, $0\le r\le1$. Doubling for symmetry leaves measure $dr$ on each half. Use $i=0,\ldots,255$ and 512 equal cells per half. Bound $t$ between $t_-$ and $t_+$ and bound $\sin(\pi r/2),\cos(\pi r/2)$ between $s_-,s_+$ and $c_-,c_+$ at the cell ends. Then $|k|\ge s_-/t_+$. On the first half of period zero use $|k'|\le t_+/3$ by the cosine integral. On other first halves bound $|k'|$ by
$$
 \max(c_+-s_-/t_+, s_+/t_--c_-)/t_- .
$$
On second halves use $(c_++s_+/t_-)/t_-$. These follow from $t k'=\cos t-k$. Add the error allowance in $J$ using $t_-$, taking $.0068$ on the initial half.

The cell touching $r=0$ is integrated separately. Since $\sin(\pi r/2)\ge r$ and $z\le J/(\sqrt{44}|k|)$, its average of $g$ is at most $1+\log(1+512J_+t_+/6)$, by integrating $-\log(512r)$. For $i\ge256$ use $J\le1.06/t$ and the identical logarithmic estimate over $0<r<1$. The two halves contribute at most
$$
 2(1.06/\pi)^2(1+1.06/6)/255
$$
in total by the integral test.

The integer scale is $10^{12}$. Taylor polynomials ending at powers 18 and 20 enclose the cosines with $\pi$ between $3.14159265358$ and $3.14159265360$. Square roots are rounded up and the subtracted fraction in $g$ is rounded down at that upper argument. This is valid because $g$ increases. To bound a logarithm above, repeatedly halve upwards until the argument is at most two. On $[1,2]$ sum the first 16 terms of twice the inverse hyperbolic tangent at $(x-1)/(x+1)$. Floor the argument and successive odd powers. The error per odd power is less than two scale units by the recurrence $2/9+2/3+1<2$. Division adds at most one per term. The series tail is at most $2(1/3)^{33}/(33(1-1/9))$. Adding 1,000 scale units suffices, including for $\log 2$.

## Conclusion

The imaginary increment in A024 divided by $\tau a^2$ is therefore at most $(1+\tau/2)1.001(.0485+22\epsilon^2)$. The bound $1.001$ follows from $|\Im G_a|\le1.027a/2$ and $|k+H|\le1$. The real increment costs at most $1.954\epsilon$ in the same units because $(3+\tau+2\log1.24)1.24^\tau<3.5$, so the averaged Hessian estimate and $\widehat I_3<3.815$ still apply. The remaining coefficient
$$
 .154-1.16\tau-(1+\tau/2)1.001(.0485+22\epsilon^2)-1.954\epsilon
$$
exceeds $.006$. Divide by $\mathcal C_p^sB\le1.12$ and apply the logarithmic dual bound with $\tau/s=2-p$. At $a=0$ or $p=2$ the identities give equality.

Run **python -B increment-check.py** with assertions enabled, in addition to the integral checks in the main paper. The scalar certificate uses nonnegative exponential sums with a geometric tail and lower logarithmic sums. It does not approximate the unknown extremizer by sampled values.
