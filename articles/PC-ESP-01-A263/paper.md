# Boundary area density and scalar curvature deficit for conformal balls

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A263

A bound on the positive part of the normalized boundary density controls the area of a conformal ball with nonnegative scalar curvature and a lower bound on mean curvature. A further test uses only the peak of the boundary logarithm above its mean. No interior closeness is assumed.

## A density criterion

Write $B=B^{n+1}$ for the closed Euclidean unit ball, $n\ge2$, $\Sigma=S^n$, $A_0=|S^n|$, $d\sigma=dS/A_0$. Let $g=e^{2u}\delta$ be smooth to the boundary, $f=u|_\Sigma$, $H_g$ the sum of the outward principal curvatures. Assume $R_g\ge0$ and $H_g\ge n$. These hypotheses follow from the corresponding assumptions of [Xiaodong Wang, Conjecture 2](https://arxiv.org/pdf/1908.03069#page=5) for this class. Put

$$
 a=(|\Sigma|_g/A_0)^{1/n}=\left(\int e^{nf}\,d\sigma\right)^{1/n},
 \qquad \rho=e^{nf}/a^n,\qquad \bar f=\int f\,d\sigma .
$$

**Theorem.** Choose conformal coordinates with $\int x f\,d\sigma=0$. Such coordinates always exist. It suffices that any one of the following tests hold in those coordinates to obtain $a\le1$ with equality only for $u=0$ there.

$$
 \|\rho\|_\infty\le2,\qquad
 \|(\rho-1)_+\|_n\le\frac{n-1}{n+3},\qquad
 n(\max f-\bar f)\le1.314550 .
$$

The first test has no lower density threshold and the second permits large peaks on small sets. For even $f$ the coordinate condition is automatic. If $\operatorname{Ric}_g\ge0$ as well, [Ros's inequality in Wang, Theorem 6](https://arxiv.org/pdf/1908.03069#page=11) gives $(n+1)|B|_g\le|\Sigma|_g$.

## Centering the logarithm

For $|y|<1$ let

$$
 T_y(x)=\frac{(1+2y\cdot x+|x|^2)y+(1-|y|^2)x}
 {1+2y\cdot x+|y|^2|x|^2}.
$$

Direct substitution and differentiation give $T_y^{-1}=T_{-y}$ and length scale $(1-|y|^2)/(1+2y\cdot x+|y|^2|x|^2)$. These maps preserve the ball. As $y\to z\in S^n$, $T_y(x)\to z$ except at $x=-z$.

Consider the first moment of the pulled-back logarithm,

$$
 L(y)=\int_\Sigma x\big[f(T_y(x))-\log(1+2y\cdot x+|y|^2)\big]\,d\sigma .
$$

The omitted constant has zero vector moment. The first term tends to zero by dominated convergence. For the second write $y=r z'$ and rotate the axis $z'$ to a fixed direction. For $r\ge1/2$ the denominator equals $(1-r)^2+2r(1+z'\cdot x)$, so the absolute logarithm after rotation is dominated by a constant plus $|\log(1+x_1)|$. By symmetry the vector is along the axis. Thus the continuous boundary value is

$$
 L(z)=-z\int x_1\log(2+2x_1)\,d\sigma .
$$

The integral is positive by pairing opposite coordinates. If $L$ had no zero, $-L/|L|$ would retract the closed ball onto its sphere, contradicting Brouwer's theorem.

## Curvature and the spectral gap

Let $P$ denote Euclidean harmonic extension. Use normalized boundary averages except where another measure is specified. Define

$$
 \begin{aligned}
 T&=A_0^{-1}\int_B|\nabla Pf|^2\,dx,\quad
 D=A_0^{-1}\int_B|\nabla u|^2\,dx,\quad
 V=\int(f-\bar f)^2d\sigma,\\
 E&=\frac1{2nA_0}\int_B R_g e^{2u}\,dx+
 \frac1n\int(H_g-n)e^f\,d\sigma,\quad
 b=\int e^f\,d\sigma,\quad c=(n-1)/2 .
 \end{aligned}
$$

The formulas $R_g e^{2u}=-2n\Delta u-n(n-1)|\nabla u|^2$ and $H_g e^f=n(1+\partial_\nu u)$ give, on integration,

$$
 1-b=E+cD,\qquad D\ge T.
$$

The second assertion is harmonic minimization. If $f_j$ are degree projections, the extensions are $r^j f_j$. Hence $T=\sum_{j\ge1}j\|f_j\|_2^2$ and $\kappa=T/V\ge2$ after centering, taking $\kappa=\infty$ at $V=0$. If all degrees one through $k-1$ vanish then $\kappa\ge k$.

## A bound integrated over exponential tilts

For $0\le t\le n$ write $\Psi(t)=\log\int e^{tf}d\sigma$, $\rho_t=e^{tf-\Psi(t)}$. In arbitrary coordinates one has

$$
 \Psi''(t)=\operatorname{Var}_{\rho_t d\sigma}(f)
 \le\int \rho_t(f-\bar f)^2\,d\sigma.
$$

The maximum of $\rho_t$ increases weakly because the derivative of its logarithm is $\max f-\int f\rho_t\,d\sigma$. By Jensen it is also bounded by $e^{t\ell}$ for $\ell=\max f-\bar f$. Thus $\Psi''\le V\min(\|\rho\|_\infty,e^{t\ell})$.

For $\Phi(s)=(s-1)_+^n$, the derivative of $\int\Phi(\rho_t)\,d\sigma$ is $\operatorname{Cov}_{\rho_t d\sigma}(\Phi'(\rho_t),f)\ge0$, as follows by pairing two independent samples. Apply Hölder to $v=f-\bar f$ and then [Beckner's sharp trace inequality as given in Yimei Li, equation (1.7)](https://arxiv.org/pdf/2612.10882#page=2). This gives

$$
 \int \rho_t v^2\,d\sigma
 \le V+\|(\rho-1)_+\|_n\|v\|_{2n/(n-1)}^2
 \le V+\|(\rho-1)_+\|_n(V+T/c).
$$

The [improved result in Li's preprint](https://arxiv.org/abs/2612.10882) would replace $1/c$ by $2^{-1/n}/c$ when $\int x|v|^{2n/(n-1)}\,d\sigma=0$. This holds for even $v$. Centering $f$ alone does not impose this extra moment. With the extra input and moment, the corresponding second threshold is $(n-1)/(n-1+4\cdot2^{-1/n})$.

Define the nonnegative weight $K(t)=(n-1)t/n$ on $[0,1]$, $K(t)=(n-t)/n$ on $[1,n]$. Its integral is $c$. For $V>0$ set

$$
 Q=\frac1{c\kappa}\int_0^n K(t)
 \min\left\{\|\rho\|_\infty,\ e^{t\ell},\
 1+(1+\kappa/c)\|(\rho-1)_+\|_n\right\}dt
$$

and take $Q=0$ for constant $f$. Twice integrating gives $\log a-\log b=\int K\Psi''\le cQT$. Therefore in any coordinates

$$
 -\log a\ge E+c(D-T)+c(1-Q)T+b-1-\log b .
$$

In particular $Q\le1$ suffices. Even $Q\le1+cT/2$ suffices since $0<b\le1$ gives $b-1-\log b\ge(1-b)^2/2\ge c^2T^2/2$, strictly in the first comparison when $b<1$. Equality in the area bound thus requires $b=1$, whence $D=0$ and $u=0$.

## Verifying the three tests

For $\kappa\ge2$ the first two tests each give $Q\le1$ directly. The first threshold can be raised to $k$ under the additional degree cancellations above. For the third put $x=n\ell$. The weighted mean $M_n(x)$ of $e^{t\ell}$ with weight $K/c$ equals

$$
 \frac{e^{n\ell}-1-n(e^\ell-1)}{nc\ell^2}
 =\sum_{j\ge2}\frac{2x^{j-2}}{j!}\sum_{i=0}^{j-2}n^{-i}
 \le\left(\frac{e^{x/2}-1}{x/2}\right)^2 ,
$$

with values at zero taken by continuity. The inequality takes $n=2$ in each coefficient. In particular $M_n(x)$ increases strictly from one to infinity for $x\ge0$. Write $x_n$ for the unique positive root of $M_n(x_n)=2$. Then $x\le x_n$ suffices, and $x_n$ increases with dimension. For a uniform test one has $1.3145500<x_2<1.3145501$. To check this use $t=x/2$, sum $S=\sum_{i=0}^{20}t^i/i!$ and enclose $e^t$ between $S$ and $S+t^{21}/(21!(1-t/22))$. At the lower endpoint the upper estimate $U$ satisfies $(U-1)^2<2t^2$. At the upper endpoint $(S-1)^2>2t^2$. These are rational comparisons.

The cutoff $x_n$ is sharp for the intermediate bound $\log a-\log b\le 2cV$ using just the logarithmic peak and the variance. To see this fix $x>0$ and take two antipodal caps of total normalized area $\varepsilon$. Put $f=x/n$ on the caps and zero elsewhere. Approximate the step inside the caps by smooth even functions between zero and $x/n$, keeping the maximum and altering a region of measure $o(\varepsilon)$. The first moments vanish. We have $n(\max f-\bar f)\le x$, $V=\varepsilon(x/n)^2+o(\varepsilon)$ and $\log a-\log b=\varepsilon(e^x-1-n(e^{x/n}-1))/n+o(\varepsilon)$. Consequently $(\log a-\log b)/(cV)$ tends to $M_n(x)$. Every larger cutoff permits smooth examples violating the intermediate bound. This sharpness statement concerns the variance estimate alone. The Dirichlet energy can be much larger than $2V$, and the cap example makes no curvature assertion.

## A family with large interior variation

For $0<\theta<1$, $s>0$ take

$$
 u(r)=\log a_0+\frac\theta2\log\frac{1+s^2}{r^2+s^2},
 \qquad a_0=1-\frac\theta{1+s^2}.
$$

At $r=1$ one has $e^{-u}(1+u')=1$. The radial and tangential sectional curvatures are respectively

$$
 e^{-2u}\frac{2\theta s^2}{(r^2+s^2)^2},\qquad
 e^{-2u}\frac{\theta((2-\theta)r^2+2s^2)}{(r^2+s^2)^2}.
$$

They are positive. The density is constant but $u(0)\to\infty$ as $s\downarrow0$ for fixed $\theta$. This example lies in the known sectional curvature case and illustrates only the absence of an interior size bound.

[Fagui Li and Yuhang Zhao, version 1](https://arxiv.org/pdf/2608.25391v1#page=11) compute the first variation in Proposition 5.2 on page 8 and derive the obstruction on page 9 in the proof of Theorem 1.3, equation (43). See also Remark 6.2. This attribution is specific to that version. [Version 2](https://arxiv.org/abs/2608.25391v2) concerns the boundary eigenvalue problem and omits the area section.

The estimates here are nonlinear and conditional on boundary data. They do not show that the Ricci and shape assumptions force one of these tests.
