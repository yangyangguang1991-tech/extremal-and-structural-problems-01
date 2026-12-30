# A half-unit height bound in the intermediate exponent range

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Question 007 · First edition

[Arithmetic](height.py) · [Certified inequalities](height.txt) · [Numerical check](height-diagnostic.py) · [Numerical output](height-diagnostic.txt)

## Proposition and scope

Let $PW_\pi^p$ consist of entire functions of exponential type at most $\pi$ with finite $p$-power integral on the real line. Define
$$
 S(t)=\sinh(t)/t,\quad S(0)=1,\quad
 K_p(y)=\sup_{0\ne f\in PW_\pi^p}
 \frac{\lvert f(iy)\rvert^p}{S(\pi p y)\int_{\mathbb R}\lvert f(x)\rvert^p\,dx},
 \qquad \mathcal C_p=K_p(0).
$$

Subject to the real-axis monotonicity theorem cited below, the following bound holds in the original height variable.
$$
 1.06\le p\le1.963,\qquad y\ge1/2
 \quad\Longrightarrow\quad K_p(y)<\mathcal C_p.
$$
This is a restricted result on [Brevig, Chirre, Ortega-Cerdà and Seip, Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57). The [announcement after (1.9)](https://arxiv.org/pdf/2612.21879#page=4) does not enumerate all the additional exponents below two. No priority claim is made. The proof uses neither of the proposed endpoint extensions in the accompanying collection.

## 1. Reduction to five scalar inequalities

Let $M_p=1/\mathcal C_p$, the least power integral under $f(0)=1$. [Ortega-Cerdà, Radchenko and Seip, Theorem 1.2](https://arxiv.org/pdf/2612.21879#page=2) proves that $pM_p$ increases strictly in $p>0$. We use this result for real-axis evaluation only.

The half-plane inequality used in [the proof of (9.2)](https://arxiv.org/pdf/2210.13922#page=57) gives
$$
 K_p(y)\le \frac p{2(1-e^{-2\pi p y})}.
$$
Indeed apply the Hardy power bound at $iy$ to $e^{i\pi z}f(z)$. Under the map $z=iy(1+\zeta)/(1-\zeta)$ the modulus of the derivative at zero is $2y$. Include the analytic $1/p$ power of the derivative in the disk function and take its power mean with normalized angular measure. This gives the factor $1/(4\pi y)$ before undoing the twist. Division by $S(\pi p y)$ gives the displayed form.

For one row with endpoints $l,h$ choose a real even trial $F$ with $F(0)=1$. Write
$$
 D_h=h\int_0^\infty \lvert F(x)\rvert^h\,dx.
$$
It suffices to prove $D_h<1-e^{-\pi l}$. In fact, for $l\le p\le h$ and $y\ge1/2$,
$$
 pM_p/2\le hM_h/2\le D_h<1-e^{-\pi l}\le1-e^{-2\pi p y}.
$$
Only membership of the trial at the right endpoint is needed. This reduction avoids interpolating the point-evaluation norm at nonzero height.

## 2. Trials

Write $k(x)=\sin(\pi x)/(\pi x)$ with its removable value. Two trial families are
$$
 C_b(x)=\frac{\cos(\pi x)}{1-4x^2}
       \prod_{j=1}^m\frac{1-x^2/b_j^2}{1-x^2/(j+1/2)^2},
 \qquad
 T_b(x)=k(x)\prod_{j=1}^m\frac{1-x^2/b_j^2}{1-x^2/j^2}.
$$
The subscript is a list. Use $T_{\varnothing}=k$. The apparent poles cancel. Each trial is even, of type at most $\pi$, equals one at zero and has decay at least of order $1/\lvert x\rvert$. All powers used in the table exceed one.

| $l$ | $h$ | Trial | Power integrated directly |
|---:|---:|---|---:|
| 1.06 | 1.30 | $C_{(1.255,2.285,3.310)}$ | 1.30 |
| 1.30 | 1.60 | $T_{(1.10,2.11,3.115,4.12)}$ | 1.60 |
| 1.60 | 1.80 | $T_{(1.045)}$ | 1.80 |
| 1.80 | 1.93 | $k$ | 1.92 |
| 1.93 | 1.963 | $k$ | 1.96 |

In the last two rows let $r$ denote the final column. The full-line integral of $k^2$ is one by Plancherel. With $\theta=(2-h)/(2-r)$, Hölder gives
$$
 D_h\le \frac h2\left(2\int_0^\infty\lvert k\rvert^r\right)^\theta .
$$
The factors of two are needed because interpolation uses the full line.

## 3. A directed trapezoid bound

Each trial has a finite expansion $\sum_a c_a k(x-a)$ at the symmetric poles of its rational part. Include zero for the sine family. At an integer or half-integer center the coefficient is the removable value $F(a)$, since differences of distinct centers are nonzero integers. To verify completeness, divide the proposed identity by $\cos(\pi x)$ or by $k(x)$ respectively. Both sides are rational. In the cosine case matching all principal parts leaves a polynomial vanishing at infinity. In the sine case both quotients are bounded at infinity and the remaining constant vanishes at zero. The code bounds absolute coefficients by taking the product with the singular factor removed and multiplying by $\pi a/2$ for positive cosine centers, or $1/2$ for positive sine centers. In the sine case $c_0=1$.

Let $L$ bound the sum of the absolute coefficients, using both signs. The normalized Fourier integral on $[-1/2,1/2]$ gives $\lvert k\rvert\le1$ and $\lvert k''\rvert\le\pi^2/3$. Thus $\lvert F\rvert\le L$, $\lvert F''\rvert\le L\pi^2/3$ and $L\ge1$. For $1<r\le2$, away from zeros,
$$
 (\lvert F\rvert^r)''=r(r-1)\lvert F\rvert^{r-2}(F')^2+
 r\lvert F\rvert^{r-2}F F''
 \ \ge -2\pi^2 L^2/3.
$$
At zeros the first derivative extends continuously with value zero. Hence adding $\pi^2L^2 x^2/3$ gives a convex function on each compact interval, by joining finitely many convex pieces with matching derivatives. Integrate the chord inequality on each interval of length $1/m_0$. The integral through $N=128$ is bounded above by the composite trapezoid sum plus
$$
 \frac{2\pi^2L^2N}{36m_0^2}.
$$
The program uses $m_0=1024$ for the first three rows and $2048$ otherwise.

## 4. Tail and arithmetic

For $x\ge N$ in the cosine case, $x^2$ times the absolute rational factor decreases. Each displaced zero is to the left of its pole, and $x^2/(4x^2-1)$ decreases. Use the value of the absolute rational factor at $N$ as $E$ and set $d=2$. For the sine case set $d=1$ and
$$
 E=\frac{\prod_{j=1}^m(j/b_j)^2}{\pi N}.
$$
Each displaced zero is to the right of its pole and all lie below $N$. The corresponding rational quotient increases to its limiting value. Thus the envelope is bounded by $E(N/x)^d$ in both cases, with the absolute sine or cosine still to be included. For the cosine use the ceiling one for its mean power. For the sine use the chord of $s^r$ in $r\in[1,2]$ at fixed $0\le s\le1$, giving mean at most $(2-r)2/\pi+(r-1)/2$. Denote this mean bound by $A$. On successive unit intervals replace the envelope by its left endpoint. An integral comparison gives the upper tail
$$
 E^r A\left(1+\frac{N}{dr-1}\right).
$$

The program bounds $\pi$ by Machin's identity with alternating remainders. The absolute trigonometric value at each node reduces to sine on the first quarter period. The maximum and zero are treated exactly. At other nodes use the upper argument and a sine polynomial through degree 21. Round upward to multiples of $10^{-13}$. All rational factors use exact integers. To bound $(a/b)^{u/v}$ from above, an initial integer proposal $n$ is increased until $n^v b^u\ge a^u 10^{13v}$. The proposal has no role in the proof of the bound. The right side of the target inequality is bounded below using the positive exponential series through index 35 evaluated at the lower argument. The resulting table is in billionths.

| $l$ | $h$ | Upper cost | Lower target | Gap, rounded down |
|---:|---:|---:|---:|---:|
| 1.06 | 1.30 | 958835471 | 964210052 | 5374582 |
| 1.30 | 1.60 | 977950045 | 983161215 | 5211170 |
| 1.60 | 1.80 | 988752112 | 993438580 | 4686468 |
| 1.80 | 1.93 | 995820817 | 996499560 | 678744 |
| 1.93 | 1.963 | 997472399 | 997673229 | 200830 |

Every certified gap is positive. In fact, the [rational height test](height-envelope.py) gives the stronger sufficient heights $0.480,0.468,0.447,0.485,0.494$, in row order. For each such $y_0$ let $U$ be the rounded upper cost divided by $10^9$. The test verifies $U < 1-1/\sum_{j=0}^{24}(2\cdot3.14159\,l y_0)^j/j!$. This is sufficient by the same monotonicity argument. Run **python -B height-envelope.py** next to height.txt for the [strict gaps](height-envelope.txt). Thus a single height $0.494$ works on the entire interval. The [floating calculation](height-diagnostic.py) instead integrates the sum of shifted sinc functions at the actual endpoint power in all five cases. It serves only to check signs, scaling and the removable values.

## Reproduction and limitation

Run **python -B height.py** and **python -B height-diagnostic.py** with Python 3.10 or later and assertions enabled. The first calculation requires only the standard library. The real-axis monotonicity input is Theorem 1.2 of the preprint linked above. Nothing here resolves the remaining rectangle $1.06<p<1.963$, $0<y<0.494$ in the full comparison problem.
