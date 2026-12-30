# Shared phases at consecutive unit frequencies and a four-frequency bound

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A371

**Abstract.** For the vanishing sums of [Graham and O'Bryant, Conjecture 5.1](https://arxiv.org/pdf/math/0407306#page=22), we retain one phase at all consecutive unit frequencies. This gives an explicit improved threshold for the row sum and a factor $1/h$ in the leading term at small positive ratios for $h$ frequencies. For four frequencies we bound the entire polynomial on a rational grid with a curvature correction. The calculation yields necessary conditions and leaves the general conjecture open.

## Rows indexed by denominators

Let $A$ be a nonempty set of distinct unit classes modulo $q$ up to sign. Represent them by $1\le x<q/2$ and write $|u|_q$ for the nonnegative distance of $u$ to $q\mathbb Z$. With modular division set

$$
 r_{xy}=|y/x|_q,\qquad w_q(r)=\frac{\sin(\pi/q)}{\sin(\pi r/q)},\qquad
 S_x=\sum_{y\ne x}w_q(r_{xy}),\qquad H_x=\sum_{y\ne x}1/r_{xy}.
$$

All sums are over $A$ unless indicated otherwise. Within a row the labels $r_{xy}$ are distinct. The row index is the denominator of the modular ratio. Inverting all vertices transposes the matrix but need not preserve the sum of representatives. In particular the subcritical result of [Tan and Zhang, Theorem 4.2](https://arxiv.org/pdf/2609.01570v2#page=10) concerns the opposite orientation with an additional size condition. In their acknowledgments, Graham and O'Bryant credit Greg Martin with the main idea of Lemma 4.5. For the Fourier method and its application to coverings, see [Graham and O'Bryant, Lemma 4.5](https://arxiv.org/pdf/math/0407306#page=19).

## Comparing the two weights

For $1\le r\le q/2$ one has

$$
 \frac1r\le w_q(r)\le\frac1r+\frac{5r}{2q^2}\le\frac1r+\frac5{4q}.
$$

The first bound follows from $|\sin(rt)|\le r|\sin t|$ for integral $r$. Put $v=(r/q)^2$, $t=\pi r/q$. The alternating series gives $\sin t/t\ge1-t^2/6+t^4/130$ since $1/120-(\pi/2)^2/5040>1/130$. Using $\pi^2<10$ and $\pi^4>90$, this is at least $1-5v/3+9v^2/13$. Multiplication by $1+5v/2$ gives an excess of $v(65-271v+135v^2)/78$, nonnegative up to $v=1/4$ by direct substitution and monotonicity of the quadratic. Thus $\sum A\le bq$ implies $|A|\le\sqrt{2bq}$ and $S_x-H_x\le 2\sqrt{b/q}$. We also use $w_q(r)\le\pi/(2r)<2/r$ by concavity.

## A family of simultaneous inequalities

Let $q\ge7$, let $u_i$ be distinct units modulo $q$, no two opposite, and assume

$$
 \sum_i\frac{\zeta^{v_i}}{1-\zeta^{u_i}}=0,\qquad
 v_i\in\mathbb Z,\qquad \zeta=\exp(2\pi i/q).
$$

Take an integer $h\ge1$ such that every integer from one through $h$ is a unit modulo $q$. Write $\theta=\pi/q$ and $L=h(h+1)/2$. In row $i$ use an inverse $c$ of $u_i$ modulo $q$. For each $j\ne i$ set

$$
 cu_j\equiv sr\pmod q,\quad s=\pm1,\quad 1<r<q/2,\qquad
 \phi_j=\theta(2c(v_j-v_i)+1-sr).
$$

Conjugate by $tc$, then divide by the term indexed by $i$. The remaining terms sum to $-1$ and have the form

$$
 \frac{\sin(t\theta)}{\sin(tsr\theta)}e^{it\phi_j}.
$$

This follows by factoring $1-e^{2iu}=-2ie^{iu}\sin u$. The phase at $t$ is a multiple of a single angle for each $j$. With $T_t(\cos u)=\cos(tu)$ set

$$
 F_h(s,r)=\max_{-1\le z\le1}
 \left(-\frac1L\sum_{t=1}^h
 t(h+1-t)\frac{\sin\theta}{\sin(tsr\theta)}T_t(z)\right).
$$

**Proposition.** In every row, using the corresponding signs and labels,

$$
 \sum_{j\ne i} F_h(s,r)\ \ge\
 \sum_{t=1}^h \frac{h+1-t}{L}\frac{t\sin\theta}{\sin(t\theta)}
 \ \ge\ 1+\frac{(h+1)(h+2)-6}{9q^2}.
$$

Indeed, take negative real parts with the positive weights in the middle sum and maximize separately in $z=\cos\phi_j$. To check the last bound, $\sin(t\theta)/(t\sin\theta)$ is the mean of $\cos((t-1-2a)\theta)$ over $0\le a<t$. Each angle has absolute value below $\pi$, so $1-\cos u\ge2u^2/\pi^2$. The mean squared integer multiplier is $(t^2-1)/3$. Hence the reciprocal ratio is at least $1+2(t^2-1)/(3q^2)$. Now use

$$
 \sum_{t=1}^h (h+1-t)t^2/L=(h+1)(h+2)/6 .
$$

In particular the right side exceeds one by at least $8/(3q^2)$ for $h=4$. The finite tests below may safely drop this increment.

## Positive small ratios

Suppose $s=1$ and $hr\le q/2$. Replacing each sine ratio by $1/(tr)$ introduces error at most $5tr/(2q^2)$ by the weight comparison. The leading part is bounded above using the classical Fejer kernel identity

$$
 0\le\left|\sum_{a=0}^h e^{ia\phi}\right|^2
 =h+1+2\sum_{t=1}^h(h+1-t)\cos(t\phi).
$$

Consequently

$$
 F_h(1,r)\le \frac1{hr}+\frac{5(h+1)(h+2)r}{12q^2}.
$$

For $h=4$ this gives $1/(4r)+25r/(2q^2)$. The estimate is local. A higher harmonic with $tr$ close to a multiple of $q$ can have a large reciprocal sine and the sign also matters.

## An integer bound on the full interval

Take $h=4$, so $(q,6)=1$, and put $M=10^8$. For $1\le t\le4$, let $d_t=|tr|_q$, $\sigma_t=1$ if $tr<q$ and $-1$ otherwise. Since $0<tr<2q$ and $t,r$ are units, $\sigma_t$ is the sign of $\sin(tr\theta)$. Put

$$
 \begin{aligned}
 a_t&=t(5-t)\sigma_t\lfloor M/d_t\rfloor,\qquad P(z)=\sum_{t=1}^4a_tT_t(z),\\
 E&=\sum_{t=1}^4t(5-t)(1+\lceil5Md_t/(2q^2)\rceil).
 \end{aligned}
$$

The function being maximized in $10MF_4$ differs from $-sP(z)$ by at most $E$ throughout $[-1,1]$. This follows by applying the weight comparison at $d_t$, allowing one for truncation, and using $|T_t|\le1$. Direct differentiation gives $|P''|\le B=4|a_2|+24|a_3|+80|a_4|$. For $D=64$ the error of linear interpolation between consecutive grid points $i/D$ is at most $B/(8D^2)$ by the interpolation remainder formula. Thus define

$$
 \begin{aligned}
 G_s&=\max\bigl(\{0\}\cup\{-sD^4P(i/D):-D\le i\le D,\ i\in\mathbb Z\}\bigr),\\
 H(s,r)&=\left\lceil\frac{E+\lceil B/(8D^2)\rceil+\lceil G_s/D^4\rceil}{10}\right\rceil .
 \end{aligned}
$$

Then $MF_4(s,r)\le H(s,r)$. Every grid value after scaling is integral. The curvature correction controls the gaps between the 129 grid points. The extra zero in the maximum can only raise the bound.

## Signs and use in a search

If the sum of the least positive exponents is strictly below $q$ and $q$ is odd, minimize the sum over simultaneous unit conjugations. If one exponent were above $q/2$, doubling would send the minimum $m$ to at most $2m-q<m$. Thus in this case all exponents in a minimizing conjugate may be taken below $q/2$. Individual sign flips need not preserve cancellation. Even for positive exponents, the ratio $cu_j$ can have either sign. The phase condition must use that sign.

The finite calculation in [companion note PC-ESP-01-A372](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A372/paper.md) tests the integer bound alongside the one- and two-frequency bounds. For the four-frequency test, sum $H(s,r)$ over columns other than the diagonal and require at least $M$. A test using the improved threshold instead would require $M+\lceil8M/(3q^2)\rceil$. No count in that study assumes the improvement. Distinct columns can maximize at inconsistent phases even when all three tests pass.
