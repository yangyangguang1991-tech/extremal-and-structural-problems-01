# Exact support on one residue class with a logarithmic error in the order of independence

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A211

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

The [elliptic calculation PC-ESP-01-A212](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A212/paper.md) evaluates the coefficient in three cases. The [omission problem PC-ESP-01-A209](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A209/paper.md) excludes a designated class and has a different threshold.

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

## Finite primal and dual certificates

In the code directory run the following with Python 3 and assertions enabled.

```
python -B grid-support.py
```

For each of 48 combinations of length, modulus and residue the program constructs rational nonnegative weights by Lagrange interpolation and verifies all moments up to the reported order. For the next degree it checks an integer polynomial with negative binomial expectation and nonnegative values on the grid. The output is therefore exact for those inputs regardless of how the candidates were found. For instance at length 42 and modulus five the orders in residue order are $5,7,5,5,5$.
