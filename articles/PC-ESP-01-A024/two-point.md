# A two-point bound for the evaluation cost

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Question 007 · First edition

[Integer checks](two-point.cjs) · [Results](two-point.txt) · [Base estimate](loss.md)

## Scope and statement

Write $S(t)=\sinh(t)/t$, with $S(0)=1$. For nonzero entire functions of type at most $\pi$ in $L^p(\mathbb R)$ let
$$
 K_p(y)=\sup_f\frac{|f(iy)|^p}{S(\pi py)\int_{\mathbb R}|f(x)|^p\,dx},
 \quad \mathcal C_p=K_p(0),\quad M_p=1/\mathcal C_p .
$$
The following bound also applies to [Brevig, Chirre, Ortega-Cerdà and Seip, Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57). It uses the trial integrals in the [base estimate](loss.md) and therefore [Ortega-Cerdà, Radchenko and Seip, Theorem 1.2](https://arxiv.org/pdf/2612.21879#page=2). In each closed row, $K_p(y)<\mathcal C_p$ for $y$ at least the stated value in original coordinates. At a common endpoint the smaller threshold applies. No assertion of priority or global resolution is made.

| Exponents | Height | Mesh denominator | Initial index |
|---|---:|---:|---:|
| 1.060 to 1.110 | 0.296 | 2000 | 3719 |
| 1.110 to 1.560 | 0.294 | 1000 | 1847 |
| 1.560 to 1.760 | 0.288 | 1000 | 1809 |
| 1.760 to 1.860 | 0.283 | 1000 | 1778 |
| 1.860 to 1.910 | 0.278 | 1000 | 1746 |
| 1.910 to 1.950 | 0.273 | 1000 | 1715 |
| 1.950 to 1.963 | 0.264 | 1000 | 1658 |

## 1. A cost inequality

Use the probability measure, extremal function and variables $X,W$ constructed in [Section 1 of the base estimate](loss.md). In particular, $EX=1$, $E(XW)=0$, $|W|=1$ almost everywhere, $N^p=E|X|^p$ and $a=|EW|$. Write
$$
 t=2\pi y,\qquad d=2/p-1,\qquad m=d(1-d).
$$
It suffices to bound $(1-e^{-pt})N^p$ from below by more than $p M_p/2$. We have $a<1$ since equality would force $W$ to be constant and would contradict the two expectation identities.

Rotate $W$ by a constant phase so that $EW=a$. Put $q=p/(p-1)>2$. For $0<s<1$, Hölder's inequality and the chord bound for the convex function $x\mapsto(1+s^2-2sx)^{q/2}$ on $[-1,1]$ give
$$
 1=|E[X(1-sW)]|
 \le N\left(\frac{1+a}{2}(1-s)^q+
             \frac{1-a}{2}(1+s)^q\right)^{1/q}.
$$
For $a>0$ choose $(1+s)/(1-s)=((1+a)/(1-a))^{p-1}$. Substitution gives
$$
 N^p\ge\frac{(1+a)^{1-p}+(1-a)^{1-p}}2
 \ge 1+\sum_{j=1}^3\frac{(p-1)(p)\cdots(p+2j-2)}{(2j)!}a^{2j}.
$$
The last step drops positive even terms in the binomial series. For $a=0$ the bound follows directly from $EX=1$. Use the larger of this estimate and the square-root estimate of the base argument.

## 2. Strengthening the moment bound

The [frequency integral](band.md) gives
$$
 a=\frac{e^{-t}(2t)^d}{\Gamma(1+d)}\,\mathbb E (1+R/t)^d ,
$$
where $R$ is gamma distributed with shape $1-d$ and rate two. For $v\ge0$,
$$
 (1+v)^d\ge1+\frac{dv}{1+(1-d)v/2}.
$$
Indeed the left derivative dominates the right derivative by concavity of $(1+v)^{(1-d)/2}$ and the tangent at zero. Take the expectation and use the probability measure obtained by multiplying the density by $R/\mathbb E R$. Jensen's inequality for the reciprocal, with mean $(2-d)/2$ in the new measure, gives
$$
 \mathbb E(1+R/t)^d\ge1+\frac{m}{2t+(1-d)(2-d)/2}.
$$

For an integer $j\ge1$ put
$$
 g_j(d)=\frac{\log(1+d/j)-d\log(1+1/j)}{d(1-d)}
       =\int_0^1\int_0^{1-s}(j+u+sd)^{-2}\,du\,ds.
$$
Direct integration proves the identity. The integrand is convex in $d$. Integrating at one, then differentiating there under the integral, gives
$$
 g_j(1)=\log(1+1/j)-\frac1{j+1},
 \qquad -g_j'(1)=g_j(1)-\frac1{2(j+1)^2}.
$$
By Euler's gamma limit, $-\log\Gamma(1+d)=m\sum_{j\ge1}g_j(d)$. Keep the first 1024 positive terms and use their supporting lines at one. The sums of $g_j(1)$ and $-g_j'(1)$ exceed 0.422 and 0.097, respectively. Thus with $w=m(0.422+0.097(1-d))$,
$$
 a\ge e^{-t}(2t)^d(1+w+w^2/2+w^3/6)
      \left(1+\frac{m}{2t+(1-d)(2-d)/2}\right).
$$

## 3. Finite comparison

Divide the exponents into the same intervals $[i/1000,(i+1)/1000]$ as in [loss.py](loss.py). Let $C_i$ be its integer output from the function **bound(i,753)**, in billionths. This is the first frequency column in the base grid. The test in [loss.txt](loss.txt) ensures that $C_i/10^9$ exceeds the relevant upper cost. No new trial integral is needed.

Let $T$ and $k_0$ be the last two columns in the table above. Test each closed interval $[k/T,(k+1)/T]$ in $t$ for $k_0\le k\le1.885T$. The inequalities $3.14159<\pi<3.14160$ give coverage up through $y=0.300$. The base estimate covers all larger heights.

In the new estimate use the lower value of $d$ in $(2t)^d$ and in the denominator, its upper value in $1-d$ in $w$, and the smaller endpoint value of $m$. The exponent of the negative exponential and the denominator use the larger $t$, while the positive power uses the smaller. If $A$ is the resulting lower bound on $a^2$, put $H=(1-\sqrt{1-A})/(1+\sqrt{1-A})$. Use the lower exponent $P=i/1000$ and the larger of the even polynomial above at $a^2=A$ and
$$
 1+PH+\frac{P(P-1)H^2}{2(1+H)} .
$$
Multiply by the lower endpoint estimate for $1-e^{-pt}$. The [program](two-point.cjs) uses the logarithm, exponential and square-root enclosures of the base method in integer units of $10^{-15}$. For the gamma sums use $\log1025=10\log2+\log(1025/1024)$ and round each reciprocal upward.

Run **node two-point.cjs** and compare with [two-point.txt](two-point.txt). The first pass tests 63,154 rectangles. Each output row gives the endpoints in thousandths, the smallest improvement over $C_i$ in billionths and the two minimizing indices. The least improvement is 8,737 billionths. This is a surplus over the first comparison column.

## 4. Verification by a second subdivision

The second computation compares with an upper enclosure of the base column before downward rounding. It uses a grid of step $1/4000$ in $t$ and starts with the full interval from the lower height converted using $3.14159$, rounded down, through $1.885$. Failed comparisons trigger bisection until they pass or another split would be impossible. Every leaf is closed and both children share the splitting point.

The unit for arithmetic is $10^{-25}$. For a positive exponent $x$ the lower enclosures of $e^x$ and $e^{-x}$ come from $(1+x/2^{40})^{2^{40}}$ and $(1-x/2^{40})^{2^{40}}$ with the bases and products rounded down. Reciprocals reverse the direction of the estimate. For powers with rational exponent below two, take the binary digits of that exponent through $2^{-44}$ and form the corresponding product of successively square-rooted bases. Each root and product is rounded in the required direction. An extra factor for $2^{-44}$ bounds a positive remainder from above since all bases exceed one.

The program compares the two costs on each leaf before printing. It checks 8,477 leaves. Each line gives the exponents in thousandths, the number of accepted leaves and a lower bound in trillionths on the smallest surplus. Both comparisons rely on the stated analytic inputs. They do not resolve the smaller positive heights outside the [local bound](axis.md).
