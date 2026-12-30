# Simple real zeros and Taylor signs for derivative extremizers in the convex range

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A222

For derivative evaluation on trigonometric polynomials and on the line we show that every normalized $L^p$ minimizer for $1\le p<\infty$ is unique, real on the line and of the prescribed parity. Every zero is real and simple, and all derivatives of that parity have strictly alternating signs at zero, including the orders above the designated one.

The question is [Gorbachev, Problem 8](https://arxiv.org/pdf/2609.32072#page=37). See the [survey discussion after equation (29)](https://arxiv.org/pdf/2609.32072#page=16), the [original article by Gorbachev and Martyanov](https://www.mathnet.ru/eng/cheb804) and their [letter to the editor](https://www.mathnet.ru/eng/cheb946). We distinguish alternation in the list of all nonzero Taylor coefficients from alternation restricted to orders of one parity. The latter is the sign property involved in the two estimates discussed in the survey.

## A sign-change argument on the circle

Consider trigonometric polynomials of degree at most $n\ge1$ on one period, or entire functions of exponential type at most one in $L^p(\mathbb R)$, with Lebesgue measure. Use $1\le p<\infty$ and normalize $F^{(r)}(0)=1$, $r=2h+\varepsilon$, $\varepsilon\in\{0,1\}$. We minimize $\|F\|_p$. Taking the real part preserves the derivative and strictly lowers the norm if the imaginary part is nonzero. For $p>1$ strict convexity gives uniqueness once existence is known.

In finite dimension existence follows by compactness. Averaging a minimizer with $(-1)^r F(-x)$ gives a minimizer of the corresponding parity. Write it as
$$
 F(x)=(-1)^h(\sin x)^\varepsilon P(\cos x),\qquad \deg P\le N=n-\varepsilon.
$$
Using $x=iz$, the derivative constraint is $\Lambda(P)=1$ with
$$
 \Lambda(P)=r![z^r](\sinh z)^\varepsilon P(\cosh z)=\sum_{j=0}^h b_jP^{(j)}(1),\quad
 b_j=\frac{r!}{j!}[z^r](\sinh z)^\varepsilon(\cosh z-1)^j.
$$
All $b_j$ are nonnegative. Either $b_0>0$ or $r$ is positive even and $b_1>0$. With $w(t)=(1-t^2)^{(p\varepsilon-1)/2}$ minimize $I(P)=\int_{-1}^1 |P|^p w$. Variation along $Q-\Lambda(Q)P$ gives
$$
 \int_{-1}^1 |P|^{p-1}\operatorname{sgn}(P)Qw=I(P)\Lambda(Q)\qquad(\deg Q\le N). \tag{1}
$$
At $p=1$ the zeros have measure zero and the difference quotients admit an integrable bound.

Let $V$ be the monic polynomial with simple zeros precisely at the interior sign changes of $P$, or one if there are none. All its derivatives at one are nonnegative. Hence
$$
 \Lambda(V)\ge0,\qquad \Lambda((1-t)V)=-\sum_{j=1}^h j b_j V^{(j-1)}(1)\le0.
$$
If $\deg V<N$, insert these two tests into (1). Both integrals are nonzero of the same sign, a contradiction. Thus $P$ has degree $N$ and all its roots are simple and interior. Its leading coefficient is positive by normalization. There are $2n$ distinct real zeros of $F$ per period. Multiplication by $e^{inx}$ makes it a polynomial of degree at most $2n$ in $e^{ix}$, so these account for all complex zeros as well.

Each factor $\cosh z-t_j$ for a root $t_j$ has strictly positive coefficients in every even degree. This gives
$$
 (-1)^{j-h} F^{(2j+\varepsilon)}(0)>0\qquad(j\ge0). \tag{2}
$$
If $N=0$ use $\sinh z$ alone. For $p=1$ every other normalized minimizer must have the same weak sign as $F$ everywhere, by equality in the triangle inequality. It vanishes at all $2n$ sign changes, so the algebraic polynomial is proportional to the first. Normalization gives uniqueness.

## Passing to the line

Scale the circle to period $2\pi n$ and frequencies $j/n$, $|j|\le n$. Normalize its extremizer $F_n$ to have integral norm one and $F_n^{(r)}(0)=C_n>0$. Let $C$ be the corresponding best derivative ratio on the line. For comparison see [Gorbachev's account of the limit theorem of Ganzburg and Tikhonov](https://arxiv.org/pdf/2609.32072#page=15). The maximum principle on the disk for the algebraic polynomial and its reversed version gives
$$
 |F_n(x+iy)|\le\|F_n\|_\infty e^{|y|}.
$$
Cauchy's estimate on circles of radius one bounds the real derivative by $e\|F_n\|_\infty$. The modulus stays above half its maximum on an interval of fixed length, so $\sup_n\|F_n\|_\infty<\infty$. Every subsequence has a locally uniformly convergent further subsequence. A limit $F$ has type at most one and $\|F\|_p\le1$ by Fatou on expanding centered periods.

For the reverse comparison take a Schwartz function $G$ whose angular Fourier transform has compact support inside $(-1,1)$. The periodization $\sum_{k\in\mathbb Z}G(x+2\pi nk)$ has the required frequencies by its Fourier coefficients. On the central period the noncentral terms and their derivatives are uniformly $O(n^{-A})$ for every fixed $A$, by rapid decay. Thus the derivative at zero and period norm tend to the respective values for $G$.

Such tests suffice. For a line competitor $H$, use $H((1-2\delta)x)\chi(\delta x)$ with $0<\delta<1/2$ and $\chi$ Schwartz of bandwidth one with $\chi(0)=1$. By Paley-Wiener in the distributional formulation the Fourier transform of $H$ is supported in $[-1,1]$. The product transform is a convolution with a smooth compactly supported function, smooth with support in $[-1+\delta,1-\delta]$. Derivatives at zero converge by the product rule and the norms by change of variables and domination. This proves $\liminf C_n\ge C>0$. Positivity follows by choosing a frequency bump with nonzero moment of order $r$. The $C_n$ are bounded by Cauchy's estimate. Each subsequential limit thus satisfies $C\le F^{(r)}(0)\le C\|F\|_p\le C$. This proves existence and $C_n\to C$.

## Simple zeros and strict signs on the line

The limit has the required parity and, by Hurwitz on each open half-plane, only real zeros. Pairing opposite roots in the order-at-most-one Hadamard factorization gives
$$
 F(z)=c z^{\varepsilon+2l}\prod_j(1-z^2/a_j^2),\qquad
 c\in\mathbb R\setminus\{0\},\quad a_j>0,\quad\sum_j a_j^{-2}<\infty.
$$
Parity removes the linear exponential. A nonzero polynomial cannot have finite integral norm, so there are infinitely many pairs. The derivative gives $l\le h$. For any real line competitor $G$ of the same bandwidth, constrained variation gives
$$
 \int_{\mathbb R}|F|^{p-1}\operatorname{sgn}(F)G
 =\|F\|_p^p\,G^{(r)}(0)/F^{(r)}(0). \tag{3}
$$
For $p=1$ dominate the unconstrained difference quotient by $|G|$ and differentiate the normalizing factor separately.

If $l\ge1$, take $G=F/z^2$. Its poles are removable, it has the same type bound and is integrable to the required power. The left side of (3) is positive and the right side negative, since consecutive nonvanishing coefficients of the indicated parity have opposite signs. Thus $l=0$. All elementary symmetric sums of any given finite order in the $a_j^{-2}$ are finite and positive, proving (2). For a repeated positive root $a$, put $G=z^2 F/(z^2-a^2)^2$. This admissible test again gives a positive left side. On the right it removes two equal factors and inserts $z^2/a^4$, giving zero for $h=0$ and a negative value otherwise. Hence all zeros are simple.

## Endpoint uniqueness on the line

Let $p=1$ and let $H$ be another minimizer with the same designated derivative. Again $HF\ge0$ everywhere, so $H$ vanishes at every zero of $F$. After removing those simple zeros, the extra real zeros have even multiplicity and nonreal ones come in conjugate pairs. If infinitely many extra zeros remain, choose finitely many pairs away from zero defining a monic nonnegative polynomial $P$ of degree $2s>r$. Then $G=z^{2s}H/P$ is entire and admissible, with $G^{(r)}(0)=0$ but with the same sign as $H$ almost everywhere. Applying (3) to $H$ gives a contradiction.

For finitely many extras, division of the Hadamard products gives $H=e^{az}P_0 F$ with $a$ real and $P_0$ a nonzero polynomial nonnegative on the line. Indeed the extra factors can be paired into real quadratics and the remaining exponential must have constant phase on real intervals. If $a\ne0$, integrability of $H$ gives a finite second absolute moment for $F$ on the growing side and parity supplies the other side. If $a=0$ and $P_0$ is nonconstant, its degree is at least two and the same conclusion holds. Now $G=z^2F$ would be admissible in (3), with positive left side and zero or negative right side by (2). This excludes both cases and normalization gives $H=F$.

The averaging step requires convexity. For a failure of full alternation below one see [companion note PC-ESP-01-A221](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A221/paper.md). No endpoint uniqueness at infinity is asserted. In particular the uniform norm for point evaluation admits many maximizers.
