# Residue-class support, constrained energy and elliptic constants

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W212 · First edition

Support on one residue class restricts the allowed weights while leaving their probabilities free. Fixed-modulus asymptotics and finite primal and dual certificates address different questions.

## Scope of the combined argument

When the modulus is two the parity exception has order $n-1$. The length-42 example depends on which residue class is imposed. Its finite enclosures alone do not determine the asymptotic coefficients.

## Articles and computations

The notation and programs in the main text follow A212. Each article below links to its complete argument, sources and reproduction instructions.

- [A212 · Elliptic integrals and forty certified digits for support on one residue class](../../articles/PC-ESP-01-A212/README.md) · [Full text](../../articles/PC-ESP-01-A212/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A212/code/README.md)
- [A211 · Exact support on one residue class with a logarithmic error in the order of independence](../../articles/PC-ESP-01-A211/README.md) · [Full text](../../articles/PC-ESP-01-A211/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A211/code/README.md)

## Main text

Let $K(n,m,c)$ be the largest order of uniformity on $n$ bits supported entirely on the weights $j\equiv c\bmod m$. Thus every marginal on at most that many coordinates is uniform. We allow arbitrary probability weights. Fix $m\ge3$ and take $n$ sufficiently large. For $m=2$ the answer is $n-1$ by parity.

[Boppana, Hastad, Lee and Viola, Theorems 2 and 3](https://people.kth.se/~johanh/bhlv.pdf#page=2) give the order of magnitude. We characterize the linear coefficient by a constrained equilibrium. For background on the constrained energy method see [Dragnev and Saff](https://www.math.vanderbilt.edu/saffeb/texts/168.pdf). We give the comparison and discretization arguments for the two density bounds used here.

Put $I=[-1/2,1/2]$, $l=1-1/m$ and $b=\pi(1-2/m)$. For $l<M<1$ maximize

$$
 \mathcal E(v)=\iint_{I^2}\log|x-t|v(x)v(t)\,dx\,dt,\qquad
                l\le v\le1,\qquad \int_I v=M.
$$

Write $v_M$ for the maximizing density, $U_M(z)=\int_I\log|z-t|v_M(t)\,dt$ and $L_M$ for the level with

$$
    v_M=l\text{ where }U_M<L_M,\qquad
    v_M=1\text{ where }U_M>L_M
$$

almost everywhere in $I$. Define

$$
              F_m(M)=\max_{y\ge0}(U_M(iy)-by)-L_M .
$$

**Theorem.** The density and level are unique, $F_m$ is continuous and strictly increasing, and its unique zero $M_m$ in $(l,1)$ satisfies

$$
                    K(n,m,c)=(1-M_m)n+O_m(\log(2n))
$$

uniformly in $c$. The logarithmic remainder will use a quantitative comparison with the Green function of the complement of $I$.

**Certified coefficients.** For the integer $D_m$ in the following display the coefficient $1-M_m$ lies strictly between $D_m/10^{40}$ and $(D_m+1)/10^{40}$.

$$
 \begin{array}{c|r}
 m&D_m\\ \hline
 3&2891469199614956297698090477549236057828\\
 4&1665722746712944548969742929659458021237\\
 5&1076461014009217832374783284039038740969
 \end{array}
$$

These are enclosures of the limiting coefficients. We reproduce the underlying [support argument PC-ESP-01-A211](../../articles/PC-ESP-01-A211/paper.md) to make the numerical result independently usable. The numerical part begins with the explicit construction of the equilibrium.

## Existence and the two comparison principles

The feasible set is weakly compact. Truncating the kernel from below at $\log\epsilon$ costs at most $2\epsilon$ in potential by the bound on density. The same argument gives continuity of energy and locally uniform convergence of potentials under weak convergence, first for the truncated kernel and then for the original one. Hence a maximum exists.

Energy is strictly concave at fixed mass. For a nonzero bounded real difference $g$ with integral zero the energy is negative. Use

$$
      -\log r=\tfrac12\int_0^\infty(e^{-tr^2}-e^{-t})\,dt/t,\qquad 0<r\le1.
$$

The kernel in parentheses is nonnegative for the distances in $I$, and integrating with $|g(x)g(u)|$ gives a finite result. The constant term cancels and each Gaussian quadratic form is strictly positive by Fourier transformation. Uniqueness follows, and reflection gives evenness.

The essential supremum of $U_M$ where $v_M<1$ is at most its essential infimum where $v_M>l$. Otherwise moving mass between sets of positive measure with uniform slack increases the energy to first order. Both sets have positive measure and together cover the interval. Continuity and connectedness force equality, giving the unique level $L_M$. Conversely the level conditions imply optimality by integrating $(U_M-L_M)(\widetilde v-v_M)$ for a competitor and using strict concavity.

Extend to the endpoints by constant densities $l,1$ and $L_l=\max_I U_l$, $L_1=\min_I U_1$. These quantities are continuous in $M$. Indeed one can approximate any competitor at nearby masses by mixing it with one of the two constant densities. Compactness and uniqueness give weak continuity. Any subsequential limit of the levels lies between the minimum and maximum potential and satisfies the level conditions by persistence of strict inequalities on compact subintervals. These properties determine the level even at the endpoints.

For $M_2>M_1$ write $D=(U_{M_2}-L_{M_2})-(U_{M_1}-L_{M_1})$. On the open set where $D<0$, the level conditions imply $v_{M_2}\le v_{M_1}$ almost everywhere on the line. Here densities are extended by zero outside $I$. Since $\Delta U_M=2\pi v_M(x)\,dx$ as a measure on the real axis, $D$ is superharmonic in that open set. It tends to positive infinity at infinity. The minimum principle therefore gives $D\ge0$.

In fact off $I$,

$$
       D(z)\ge(M_2-M_1)\log|2z+\sqrt{4z^2-1}|,
$$

with the square root asymptotic to $2z$. Subtract the right side. The difference is harmonic in the slit domain, extends harmonically across infinity after cancellation of the logarithmic terms and has nonnegative boundary values. Apply the minimum principle on the sphere with the slit removed.

Next fix $M$ and omit the mass subscript. For $a>0$, $x>0$, consider $U(a+x+iy)-U(a-x+iy)$. Where the difference is negative it is superharmonic. Indeed if $a+x\in I$ then $a-x\in I$ and the level conditions order the densities. Otherwise the first density is zero. The boundary value at $x=0$ is zero and the difference tends uniformly to zero at infinity. This proves that $U(x+iy)$ is nondecreasing in $x\ge0$ by reflection about each such $a$.

## The saddle and a lower bound for the change in mass

In the open first quadrant $U_x$ is nonnegative harmonic and nonconstant, hence positive. It vanishes on the positive imaginary axis. Its derivative in the positive horizontal direction is strictly positive there, by the first Fourier coefficient formula on a small circle centered at $iy$ and contained in the upper half-plane. The values of $U_x$ have the sign of the horizontal coordinate by symmetry. Thus $U_{xx}(iy)>0$ and $U_{yy}(iy)<0$. Also

$$
                U_y(iy)=\int_I\frac{y v(t)}{t^2+y^2}\,dt .
$$

This decreases from a limit at least $\pi l>b$ to zero. There is a unique maximizing $y_*>0$ with derivative $b$. All such points lie in a common compact subinterval of $(0,\infty)$ by comparison with the two constant densities. They vary continuously since the maximizer is unique.

Consequently $F_m$ is continuous, and evaluating the quantitative comparison at the smaller mass's maximizer gives

$$
              F_m(M_2)-F_m(M_1)\ge c_m(M_2-M_1),\qquad c_m>0.
$$

Indeed the logarithm there is $\operatorname{arsinh}(2y_*)$. We have $U_1(0)=L_1$ and $F_m(1)>0$. At the other end $L_l=-l$ and

$$
 U_l(iy)/l=\log\sqrt{1/4+y^2}-1+2y\arctan(1/(2y)).
$$

The maximizer is $\tfrac12\tan(\pi/(2(m-1)))$, giving $F_m(l)=l\log(1/(2\cos(\pi/(2(m-1)))))<0$. This proves the assertion about the zero. At that zero $U(0)<L$ since the maximizing point is strictly positive. The same strict gap persists in a fixed neighborhood of $M_m$.

## Rounding on the allowed grid

Let $X$ be binomial with parameters $n,1/2$ and set

$$
 \begin{aligned}
 t_j&=(j-n/2)/n,\quad B_j=2^{-n}\binom nj,\quad C_n=n!/(2^n n^n),\\
 T_n&=\{t_j:0\le j\le n\},\qquad G_n=\{t_j:j\equiv c\bmod m\},\\
 P_A(z)&=\prod_{s\in A}(z-s),\qquad D_n=P_{T_n}.
 \end{aligned}
$$

Then $B_j=C_n/|D_n'(t_j)|$. The desired order $k$ exists exactly when nonnegative weights on $G_n$ match $\mathbb E P(t_X)$ for polynomials of degree at most $k$. Necessity follows by expanding powers of the number of ones. For sufficiency sample the weight first and choose uniformly in that layer. The probability of ones on $s\le k$ specified bits is the corresponding falling factorial moment divided by $(n)_{\underline s}$, and inclusion and exclusion give all patterns.

Keep $M$ in a sufficiently small closed neighborhood of the zero. All constants in this argument may depend on $m$ but are uniform there. Choose $Y\subset G_n$ by rounding the measure $n(1-v)\,dt$. At each grid point integrate this measure on the cell of length $m/n$ centered there, extending it by zero outside $I$. The result is in $[0,1]$. Take successive integer parts of the cumulative sums and select a point when the integer increases. The count on every interval differs from the measure by $O_m(1)$, allowing for the two ends. Thus $|Y|=n(1-M)+O_m(1)$.

We will use

$$
   \max_{t\in Y}U(t)\le L+O_m(\log(2n)/n),\qquad
   \min_{t\in G_n\setminus Y}U(t)\ge L-O_m(\log(2n)/n).
$$

Indeed each cell wholly in $U<L$ inside $I$ is selected and each cell in $U>L$ is omitted. Cells near the endpoints use $U(\pm1/2)\ge L$. The potential has modulus of continuity $O(\eta\log(2/\eta))$ at distances $\eta<1/2$, uniformly by splitting the logarithmic integral within $2\eta$ and using the derivative bound outside. A selected endpoint cell contains positive measure of $1-v$ and hence some point with $U\le L$.

When $n-2c\equiv m\bmod 2m$, the grid is symmetric with zero midway between its central two points. In this case a second choice of $Y$ is available. Select the central pair, which lies in $U<L$ for large $n$. Group subsequent positive points into adjacent pairs and use the same rounding on their double cells, dividing the mass by two and choosing both or neither. Reflect to the negative side. Omit any last unpaired endpoint. The interval discrepancy remains bounded and the same potential bounds hold using the doubled diameter. Now $|Y|\equiv2\bmod4$ and $P_Y\ge0$ on $G_n$ since each pair consists of consecutive allowed nodes.

For $R=T_n\setminus Y$ the count differs from $nv(t)\,dt$ by $O_m(1)$ on intervals. Uniformly at all grid weights,

$$
          \log\prod_{s\in R\setminus\{t\}}|t-s|
                  =nU(t)+O_m(\log(2n))\qquad(t\in T_n).
$$

Integrate by parts with the logarithm truncated at distance $1/n$, whose total variation is $O(\log(2n))$. The self term is removed and all other distances are at least $1/n$. Restoring the continuous logarithm costs at most two. On compact sets off the real axis the error for $\log|P_R|$ and every fixed derivative is $O_m(1)$ by the same discrepancy estimate. These estimates persist on adding or deleting one point.

## The sign of the first frequency

Put $H=U(iy_*)-by_*$, $\theta_0=2\pi/m$. For $A=Y$ or $Y$ with one point deleted, write $Q=P_{T_n\setminus A}$. Residues on a positively oriented rectangle enclosing $I$ give

$$
 S_\theta(A)=\sum_{j=0}^n B_j e^{i\theta(j-n/2)}P_A(t_j)
       =\frac{i^n C_n}{2\pi i}\oint\frac{e^{-i(\pi-\theta)nz}}{Q(z)}\,dz .
$$

Indeed $D_n'(t_j)=(-1)^{n-j}C_n/B_j$ and $i^n e^{-i\pi nt_j}=(-1)^{n-j}$. Use the two heights $\pm y_*$ and fixed sufficiently distant vertical sides. For $\theta_0\le\theta\le\pi$, on the upper side the logarithm of the integrand's modulus is bounded by

$$
    n((\pi-\theta)y_*-U(x+iy_*))+O_m(1)
                  \le -nH-n(\theta-\theta_0)y_*+O_m(1).
$$

The lower side costs no more. On the vertical sides every factor of $Q$ is uniformly large and the degree divided by $n$ is bounded below. Thus $|S_\theta(A)|\ll_m C_n e^{-nH}$ and for each of the finitely many larger modular frequencies we save a further exponential factor.

In the symmetric construction with $A=Y$, set $r=|Y|$, $q=n+1-r$ and $U_n=n^{-1}\log|Q|$. There is a $y_n=y_*+O_m(1/n)$ with $(U_n)_y(iy_n)=b$ by derivative comparison, strict curvature and compactness. Move the upper side to this height. By symmetry

$$
       Q(iy_n)=i^q|Q(iy_n)|,\qquad Q'(iy_n)/(n Q(iy_n))=-ib .
$$

Near the midpoint divide the integrand by its central value. From a local analytic logarithm the quotient is

$$
   \exp\{n(-\kappa_n x^2/2+O_m(|x|^3))\},\qquad
   \kappa_n=(U_n)_{xx}(iy_n)=U_{xx}(iy_*)+O_m(1/n)>0 .
$$

The second derivative is real by symmetry. The lower curvature bound and the third derivative bound are uniform since the saddle stays in a compact set away from the real axis. Gaussian domination after the change $x=u/\sqrt n$ gives a relative $o(1)$ uniformly. Outside a fixed small neighborhood strict horizontal monotonicity and compactness give exponential decay relative to the center. The lower side is also exponentially smaller at $\theta_0$ since $b>0$.

The upper side runs from right to left. Its contribution gives

$$
 S_{\theta_0}(Y)=\frac{-i^{n-q}}{2\pi i}\,C_n
     \frac{e^{bny_n}}{|Q(iy_n)|}
       \sqrt{\frac{2\pi}{n\kappa_n}}(1+o(1)).
$$

The sum is real by symmetry. Since $n-q=r-1$, its sign is $(-1)^{r/2}$ and its magnitude is comparable to $C_n n^{-1/2}e^{-nH}$ by the bounded discrepancy estimate off the real axis.

## Constructing the weights and excluding higher orders

Start with mass $mB_j$ on each allowed weight and write the discrepancy functional

$$
       \mathcal D(P)=\sum_{t_j\in G_n}mB_jP(t_j)-\mathbb E P(t_X).
$$

The roots of unity filter expresses $\mathcal D(P_A)$ as a sum of the nonzero modular modes $e^{i\theta(n/2-c)}S_\theta(A)$ using representatives in $(-\pi,\pi]$ and conjugation for negative angles.

Take $M=M_m+C\log(2n)/n$ with a sufficiently large fixed $C$. Thus $H-L=F_m(M)\ge c_m C\log(2n)/n$. For $a=t_j\in Y$ let $p_a=P_{Y\setminus\{a\}}/P_Y'(a)$. Uniformly we have

$$
 \frac{|\mathcal D(p_a)|}{B_j}
   \ll_m e^{-nH}\frac{|D_n'(a)|}{|P_Y'(a)|}
   =e^{-nH}\prod_{s\in R}|a-s|
   \le\exp\{-n(H-L)+O_m(\log(2n))\}.
$$

The constants in the logarithmic error are uniform in the chosen neighborhood, so $C$ can be fixed to make this tend to zero. Subtract $\mathcal D(p_a)$ from the initial weight at each $a\in Y$. All weights remain positive and Lagrange interpolation gives exact agreement through degree $|Y|-1$, including normalization. This proves the lower bound.

For the reverse direction take $M=M_m-C\log(2n)/n$ and first impose $n-2c\equiv m\bmod 2m$. Use the symmetric paired construction and $P=P_Y$. The polynomial is nonnegative on the allowed grid, vanishes on $Y$ and satisfies

$$
         B_j|P(t_j)|=\frac{C_n}{\prod_{s\in R\setminus\{t_j\}}|t_j-s|}
             \le C_n\exp(-nL+O_m(\log(2n)))
$$

at each remaining allowed node. The same bound with adjusted constant holds for the total initial weighted sum. But the phases of the two lowest frequencies in the filter both equal $-1$ and $r\equiv2\bmod4$. Thus $\mathcal D(P)$ is positive of size comparable to $C_n n^{-1/2} e^{-nH}$, since the other frequencies are exponentially smaller. With $C$ sufficiently large this dominates the initial sum, giving $\mathbb E P(t_X)<0$. No allowed measure can match degree $r$.

Finally reduce $n$ by $0\le e<2m$ so the congruence holds for $n-e,c$. Conditioning $e$ specified bits to be zero preserves the support constraint and gives order $k-e$ if $k\ge e$. This costs only $O_m(1)$, proving the uniform upper bound. This step and the constants in the saddle argument are specific to fixed $m$.

## Constructing the equilibrium with elliptic integrals

We now compute the coefficient by an explicit family and prove that it reaches the zero. No shape assumption on an unknown maximizing density is required. Put $d=1/2$, take $0<p<q<d$ and write

$$
 A=d^2-p^2,\quad B=d^2-q^2,\quad R=\sqrt{AB},\qquad
 D(z)=\sqrt{(z^2-p^2)(z^2-q^2)} .
$$

Choose $D(z)\sim z^2$ at infinity with cuts on $[-q,-p]$ and $[p,q]$. It is negative on $[0,p)$ and positive beyond $q$. Let $W(x)=|D(x+i0)|$ and set

$$
 M=R\frac{\displaystyle\int_0^p\frac{dx}{(d^2-x^2)W(x)}}
             {\displaystyle\int_0^p\frac{dx}{W(x)}},\qquad
 N(x)=-M+\frac{R}{d^2-x^2}.
$$

Since $R/d^2<M<R/A$, $N$ changes sign once from negative to positive on $(0,p)$ and stays positive on $[p,d)$. Put $g(x)=N(x)/(\pi W(x))$ for $p<x<q$ and $J=\int_p^q g$. Impose $J=1/m$. The even density

$$
 v(x)=\begin{cases}
 l,& |x|\le p,\\
 1-\displaystyle\int_{|x|}^q g(t)\,dt,&p<|x|<q,\\
 1,&q\le |x|\le d
 \end{cases}
$$

is continuous and increases strictly with $|x|$ on the free intervals.

Write $T(z)=\int_I v(t)/(z-t)\,dt$. Integration by parts with the endpoint jumps gives

$$
 T'(z)=\frac{2d}{d^2-z^2}+\int_p^q\frac{2t g(t)}{z^2-t^2}\,dt
              =\frac{-M+R/(d^2-z^2)}{D(z)} .
$$

For the second equality substitute $u=t^2$ and use

$$
 \frac1\pi\int_{p^2}^{q^2}\frac{du}{(z^2-u)\sqrt{(u-p^2)(q^2-u)}}=\frac1{D(z)} .
$$

This follows by the cosine and half-angle substitutions for real $z>q$, then by continuation. Use partial fractions for the term with both denominators, $D(d)=R$ and $2d=1$. Comparison at infinity gives $\int v=M$.

The boundary values of $\operatorname{Re}T'$ on the three successive positive intervals are $-N/W,0,N/W$. They integrate to $U_x$ starting at zero. Indeed one may integrate from $i\epsilon$ along a horizontal segment and let $\epsilon\downarrow0$, since the singularities at $p,q$ are at worst inverse square roots and $\operatorname{Re}T(i\epsilon)=0$. The definition of $M$ gives $\int_0^p N/W=0$. Thus $U_x$ first rises then falls to zero at $p$, vanishes through $q$ and is positive afterwards. This verifies the required inequalities at level $L=U(p)$ and proves optimality.

## One free parameter

Set $r=p/q$ and write

$$
 \mathcal K_r(u)=\int_0^u\frac{dt}{\sqrt{(1-t^2)(1-r^2t^2)}} .
$$

We show that $J=1/m$ is equivalent to $\mathcal K_r(2q)=\mathcal K_r(1)/m$, which determines $q$ uniquely for each $0<r<1$.

Temporarily replace $d$ by $h>q$ in the integral definitions of $M,J$ with $p,q$ fixed. Write $R_h=D(h)$, $M_h,J_h$ for the resulting quantities. Define

$$
 \mathcal R(f)=\int_p^q f(x)\frac{dx}{W(x)}
   -\frac{\int_p^q dx/W(x)}{\int_0^p dx/W(x)}
      \int_0^p f(x)\frac{dx}{W(x)} .
$$

This annihilates constants and $\pi hJ_h=\mathcal R(hR_h/(h^2-x^2))$. Differentiating and expanding the square of $D$ gives

$$
 \partial_h\frac{hR_h}{h^2-x^2}
    =\frac1{R_h}\left(h^2-x^2-D(x)\partial_x\frac{xD(x)}{h^2-x^2}\right).
$$

After division by $W$ the last term in parentheses is a constant times a total derivative on each interval, with zero endpoint contributions. Hence $(hJ_h)'=-\mathcal R(x^2)/(\pi R_h)$. At infinity $hJ_h\to0$ by cancellation of the constant $h$ in the expansion $h+O(1/h)$. Thus $hJ_h$ is proportional to $\int_h^\infty du/D(u)$.

As $h\downarrow q$ we have $M_h\to0$. The measure with density $2xR_h/(\pi(h^2-x^2)W(x))$ on $(p,q)$ is a probability by the arcsine integral. It concentrates at $q$, by bounding on intervals separated from $q$. Integrating $1/(2x)$ shows $J_h\to1/(2q)$. Substitution of $t=q/u$ now yields

$$
 2hJ_h=\frac{\int_h^\infty du/D(u)}{\int_q^\infty du/D(u)}
                 =\frac{\mathcal K_r(q/h)}{\mathcal K_r(1)} .
$$

Return to $h=1/2$ to obtain the asserted equation.

The resulting $q$ and $M$ vary continuously with $r$. Two choices with equal mass must have identical densities by uniqueness and therefore the same endpoints by strict increase in the free interval. Thus $M$ is strictly monotone. At $r\downarrow0$, $2q\to\sin(\pi/(2m))$, $p\to0$ and the bounds on $M$ give $M\to\cos(\pi/(2m))$. In this limit $U(0)=L$ by continuity, so $F_m>0$. At $r\uparrow1$, $\mathcal K_r(1)$ diverges, forcing $p,q\to1/2$ and $M\to l$, where $F_m<0$. This proves strict decrease and that the family contains the desired zero.

## Computing the signed height

From $T'$ and harmonicity,

$$
   -U_{yy}(iy)=\frac{M-R/(d^2+y^2)}{\sqrt{(p^2+y^2)(q^2+y^2)}}>0 .
$$

The initial vertical derivative is $\pi l$ since the central density is constant. Thus the unique positive saddle $y$ solves

$$
   \int_0^y\frac{M-R/(d^2+t^2)}{\sqrt{(p^2+t^2)(q^2+t^2)}}\,dt=\pi/m.
$$

Set $\tau=\sqrt{(p^2+y^2)/(q^2+y^2)}$, $\gamma=\sqrt{B/A}$ and $V(w)=M\operatorname{artanh}w-\operatorname{artanh}(\gamma w)$. Then

$$
                       F_m(M)=V(\tau).
$$

Indeed integrating by parts using $U_x(p)=0$ gives $L-U(0)=\int_0^p xN(x)/W(x)\,dx=-V(r)$ by substituting $w=\sqrt{(p^2-x^2)/(q^2-x^2)}$. On the vertical axis $U_y(iy)=b$ gives $U(iy)-by-U(0)=\int_0^y -t U_{yy}(it)\,dt=V(\tau)-V(r)$ using $w=\sqrt{(p^2+t^2)/(q^2+t^2)}$. Subtraction proves the formula.

## Verifying the intervals

Use both commands below from the code directory with Node.js and BigInt support.

```
node class-intervals.cjs
node elliptic-classes.cjs
```

The first program tests two exact decimal choices of $p$ for each modulus. The trial centers for $q,y$ need no accuracy assumption. Opposite signs at $q_0\pm10^{-52}$ bracket a root of $\pi J=\pi/m$ by continuity. Substituting that entire interval, opposite signs at $y_0\pm10^{-49}$ bracket the saddle. The interval for $V(\tau)$ has strict sign on each resulting box. Both signs occur for each modulus, and both intervals for $1-M$ lie strictly within the claimed decimal cell. Strict increase of $F_m$ as a function of mass proves the result. The last two pairs of output integers enclose $1-M,F_m(M)$ after multiplication by $10^{-45}$. The second program checks wider boxes with a different coefficient recursion and outputs endpoints in units of $10^{-12}$.

For the denominator in $M$ substitute $x=pu/\sqrt{1+u^2}$. The integral becomes

$$
   \int_0^\infty\frac{du}{\sqrt{(1+u^2)(q^2+(q^2-p^2)u^2)}} .
$$

For the numerator include $(1+u^2)/(d^2+A u^2)$ and the external $R$. For $\pi J$ use $x^2=(p^2+q^2u^2)/(1+u^2)$, giving

$$
 \int_0^\infty\frac{R(1+u^2)/(A+B u^2)-M}
                     {\sqrt{(1+u^2)(p^2+q^2u^2)}}\,du .
$$

Invert the variable on the part above one. For the saddle equation scale $t=yu$. All resulting integrals use a numerator linear in $t^2$ and three positive affine denominators in $t^2$ to powers $1/2,1/2,1$. The upper limit is one.

Split at $0,1/16,2/16,4/16,8/16,1$. On a panel $[s_0,s_1]$ put $t^2=X+D w$ using the midpoint and half-length of the squared interval. The moments $I_k=\int_{s_0}^{s_1}w^k\,dt$ satisfy

$$
        I_0=s_1-s_0,\quad
        (2k+1)I_k=s_1-(-1)^k s_0-2k(X/D)I_{k-1}
$$

by differentiating $t w^k$. After constant factors are taken out, expand the reciprocal denominator as $H(-w)$ where

$$
     H(z)=\prod_{j=1}^3(1-c_j z)^{-\alpha_j}=\sum_{k\ge0}h_k z^k,
         \qquad(\alpha_1,\alpha_2,\alpha_3)=(1/2,1/2,1).
$$

The $c_j$ are nonnegative from the formulas, with upper bounds below $0.61$ checked in the programs. Thus $0\le h_k\le(k+1)0.61^k$ by comparison with $(1-0.61z)^{-2}$. The numerator has magnitude at most three. Before restoring the constant the tail after $N$ terms is bounded by

$$
         3(0.61)^N\left(\frac{N+1}{0.39}+\frac{0.61}{0.39^2}\right).
$$

This is below $10^{-58}$ at $N=300$ and below $10^{-16}$ at $N=90$. The longer calculation uses the identity

$$
        \prod_j(1-c_jz)H'(z)=
       \left(\sum_j\alpha_j c_j\prod_{i\ne j}(1-c_i z)\right)H(z).
$$

Matching powers from $H(0)=1$ uses only three previous coefficients. Each $h_k$ is nondecreasing in every $c_j$ by its positive series expansion. We run the recurrence separately at the lower and upper corners, intersecting the parameter bounds with the nonnegative axis. The shorter calculation uses $k h_k=\sum_{i=1}^k(\sum_j\alpha_j c_j^i)h_{k-i}$ from the logarithmic derivative.

The interval units are $10^{-220}$ and $10^{-62}$ respectively. Addition is exact, products enclose all four endpoint products with an extra unit in each direction after truncation toward zero, and positive reciprocals and integer square roots round outward. We use Machin's formula $\pi=16\arctan(1/5)-4\arctan(1/239)$ and reduce inverse hyperbolic tangents by powers of two in the logarithm. For arguments of magnitude at most $1/2$ the remainder after $J_0$ odd terms is at most $2^{-2J_0-1}/(1-1/4)$. The first calculation takes 120 terms and widens by $10^{-70}$, the other takes 90 and widens by $10^{-53}$. The trial parameters enter as decimal strings.

## Additional arguments and certificates

### [A211](../../articles/PC-ESP-01-A211/paper.md)

### Finite primal and dual certificates

In the code directory run the following with Python 3 and assertions enabled.

```
python -B grid-support.py
```

For each of 48 combinations of length, modulus and residue the program constructs rational nonnegative weights by Lagrange interpolation and verifies all moments up to the reported order. For the next degree it checks an integer polynomial with negative binomial expectation and nonnegative values on the grid. The output is therefore exact for those inputs regardless of how the candidates were found. For instance at length 42 and modulus five the orders in residue order are $5,7,5,5,5$.

## Attribution within the study

**A211 and A212.** The elliptic parametrization enters the argument at fixed modulus. A211 supplies the finite primal and dual tests. The forty-digit enclosures concern three limiting coefficients. The remainder depends on the modulus.
