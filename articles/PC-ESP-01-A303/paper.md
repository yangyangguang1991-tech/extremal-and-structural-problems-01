# Exterior and interior balls of equal rank at small volume

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A303

We compare the two radial orientations at fixed rank and equal mass. A derivative ratio crosses one exactly once. The proof uses an elementary quartic for real gamma shapes at least one and a separate finite enclosure in rank one.

## Theorem

Let $X,Y$ be independent standard Gaussian vectors in $\mathbb R^n$. Write $\gamma_n$ for their common law. For $0<|\rho|<1$ set

$$
 \begin{aligned}
 P_\rho f(x)&=\mathbb E f(\rho x+\sqrt{1-\rho^2}Y),\\
 S_\rho(E)&=\langle 1_E,P_\rho 1_E\rangle,\qquad m(E)=\int_E x\,d\gamma_n,\\
 J_\rho(E)&=S_\rho(E)-\rho|m(E)|^2 .
 \end{aligned}
$$

[Heilman's research statement, Conjecture 4](https://stevenheilman.org/~heilman/recentv13.pdf#page=12) asks about round cylinders for symmetric sets at positive correlation. See [Heilman's paper](https://arxiv.org/pdf/1511.00382#page=5) for the one-dimensional low-correlation result and the obstruction to using only balls and their complements of the full ambient dimension in general. All equality statements here are modulo null sets.

For every $k\ge1$, $p=k/2$ and $0<a<1/2$, let $x,y$ denote the lower and upper $a$-quantiles of a unit-rate gamma variable of shape $p$. Then

$$
       S_\rho(\{|z|^2/2>y\})>S_\rho(\{|z|^2/2<x\}),\qquad
       z\in\mathbb R^k,\quad 0<|\rho|<1 .
$$

The same holds after adding any free coordinates. At half volume the two probabilities are equal by complementation. The boundary formulas and median bounds are included from [companion note PC-ESP-01-A298](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A298/paper.md). A separate heat equation proof for arbitrary pairs of volumes is given in [companion note PC-ESP-01-A306](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A306/paper.md).

## The joint gamma law

Let $X,Y$ be standard Gaussian vectors in $k$ dimensions with corresponding correlation $\rho$ and independent coordinate pairs. Write $p=k/2$, $s=\rho^2$, $U=|X|^2/2$, $V=|Y|^2/2$. A two-dimensional Gaussian integral for each coordinate gives

$$
 \mathbb E e^{-tU-uV}=[1+t+u+(1-s)tu]^{-p}.
$$

This is the classical Kibble bivariate gamma law. For the negative binomial mixture and the earlier work of Wicksell and Kibble see [LMoudden and Marchand, Example 1.1](https://www.usherbrooke.ca/mathematiques/fileadmin/sites/mathematiques/documents/Recherche/Publications/Rapports_de_recherche/rr171.pdf#page=2). For any real $p>0$, take $J$ with probability generating function $((1-s)/(1-sz))^p$. Given $J=j$, take independent gamma variables of shape $p+j$ and scale $1-s$. Substitution into the generating function gives the displayed transform. Thus the representation holds by uniqueness, and each marginal is a unit-rate gamma of shape $p$. We use $G_p$ for such a variable, and $x_p$ for its median.

## Median estimates and the endpoint coefficient

Write $d_p=p-x_p$. By the Chen-Rubin bounds and [Berg and Pedersen, p. 2 and Theorem 3.3 on p. 7](https://arxiv.org/pdf/math/0411282#page=2), together with their [strict convexity theorem](https://arxiv.org/pdf/math/0609442#page=1),

$$
             0<d_p<1/3,\qquad 0<d_p'<1,\qquad d_p''<0 .
$$

For the positivity of $x_p'$ one can also use strict convexity and increase of the median by independent gamma addition. We compare any $p<q$ in $\{1/2\}\cup[1,\infty)$. Define

$$
       e=\frac{d_q-d_p}{x_q-x_p},\qquad
       H_p=\sqrt{2\pi}\,x_p^{p-1/2}\exp(-x_p)/\Gamma(p).
$$

We show $d_p>27/100$, $e<2/25$, $pe<3/20$ and $H_p>H_q$.

First $x_{1/2}<23/100$. At $b=23/100$ the distribution function is bounded below by

$$
       \frac{2\sqrt b}{\sqrt\pi}(1-b/3+b^2/10-b^3/42)>1/2
$$

using the cubic exponential lower bound and $\pi<22/7$. Also $0.693<x_1=\log2<0.7$ by the series $2\sum_{j\ge0}3^{-2j-1}/(2j+1)$. The largest relevant secant slope of $d$ is bounded by its slope from $1/2$ to one. Indeed for $p\ge1$ use the left secant ending at one and concavity, and for $p=1/2$ use $q\ge1$. That slope is less than $0.037/0.5$, so $e<37/463<2/25$. For $p\ge1$,

$$
 p d_p'\le\frac{p}{p-1/2}(d_p-d_{1/2})<2(d_p-27/100).
$$

Thus $pe\le p(1+e)d_p'<(27/25)2(1/3-27/100)<3/20$. At $p=1/2$ the bound follows directly.

The same elementary bounds give $H_{1/2}^2=2\exp(-2x_{1/2})>\pi\log(2)/2=H_1^2$. For continuous $p\ge1$, write $x=x_p$, $d=d_p$, $\psi=\Gamma'/\Gamma$. We use

$$
 \log p-\psi(p)-\frac1{2p}
 =\int_0^\infty e^{-pt}
       \left(\frac1{1-e^{-t}}-\frac1t-\frac12\right)dt<\frac1{12p^2}.
$$

Differentiate both sides of the identity using $\psi'(p)=\sum_{j\ge0}(p+j)^{-2}$ and use the common limit zero at infinity, by log convexity of $\Gamma$ and its unit-step recurrence. The integrand bracket is below $t/12$ since $\coth v<1/v+v/3$ for $v=t/2>0$, obtained by comparing series after multiplying by $v\sinh v$. Consequently

$$
 \begin{aligned}
 x(\log H_p)'&=x[\log(1-d/p)+\log p-\psi(p)]+(d-1/2)(1-d_p')\\
 &<\frac1p[1/12-d(1-d)/2+(1/2-d)p d_p'] .
 \end{aligned}
$$

Here expanding the logarithm gives $x\log(1-d/p)\le-d+d^2/(2p)+d^3/[6p(p-d)]$, and the last term is below $d/(12p^2)$ since $2pd^2<p-d$. The bracket is negative as

$$
 \frac{d(1-d)}2-\frac1{12}-2(1/2-d)(d-27/100)
 =\tfrac32d^2-\tfrac{26}{25}d+\tfrac{14}{75}>0
$$

by its negative discriminant. This proves the endpoint comparisons. In particular $H_p\downarrow1$ along these shapes by Stirling and boundedness of $d_p$.

## Differentiating the joint probability

Denote the joint density by $f_{p,s}$. For $x,y>0$ the derivative with respect to $s$ of the joint lower probability at $(x,y)$ is

$$
                           p f_{p+1,s}(x,y).
$$

Indeed the Laplace transform of the distribution function is the joint transform divided by $tu$. Differentiating yields $p[1+t+u+(1-s)tu]^{-p-1}$. To justify inversion, integrate this identity between two $s$ values strictly below one, then use uniqueness. The probabilities and integrated densities are continuous on the open quadrant by the mixture, with locally uniform convergence of the density series by its factorial denominators. This gives pointwise identities, then differentiation in the upper endpoint. The same formula holds for joint upper probabilities by fixed marginals.

Let $F_p(s)=\Pr(U\le x_p,V\le x_p)$. For $x=x_p$ summing the mixture gives

$$
 F_p'(s)=\frac{x^p s^{-p/2}\exp(-2x/(1-s))}{\Gamma(p)(1-s)}
               I_p\left(\frac{2x\sqrt s}{1-s}\right),\qquad
 I_p(z)=\sum_{j\ge0}\frac{(z/2)^{2j+p}}{j!\,\Gamma(j+p+1)} .
$$

The same derivative expression works at any common threshold $x$. Introduce the reversed parameter $a=(1-s)/(1+s)$, used here only as a change of variable. Define

$$
 \begin{aligned}
 R_p(a)&=2\pi\sqrt{1-s^2}\,F_p'(s)\\
 &=\frac{2\pi x^p}{\Gamma(p)}a^{-1/2}\exp[-x(1+a)/a]
     \left(\frac{1+a}{1-a}\right)^{p/2}
     I_p\left(\frac{x\sqrt{1-a^2}}a\right).
 \end{aligned}
$$

It is positive, with a positive analytic extension at $a=1$ by the series. At the other end $R_p(0+)=H_p$. Indeed expansion and beta integration give

$$
 I_p(z)=\frac{(z/2)^p}{\sqrt\pi\,\Gamma(p+1/2)}
        \int_{-1}^1 e^{zu}(1-u^2)^{p-1/2}\,du .
$$

With $v=z(1-u)$ the normalized expression $\sqrt{2\pi z}\exp(-z)I_p(z)$ becomes the integral of the rate-one gamma density of shape $p+1/2$ times $(1-v/(2z))^{p-1/2}1_{\{0<v<2z\}}$. Dominated convergence for $p\ge1/2$ gives limit one. The factor $\exp(x/a)$ cancels in $R_p$, leaving the stated endpoint.

## The differential comparison

From its series $I_p$ satisfies $z^2 I_p''+z I_p'-(z^2+p^2)I_p=0$. With derivatives in $a$, substitution yields

$$
 \begin{aligned}
 M R_p''+N_p R_p'-P_p R_p&=0,\\
 M&=a^2(1-a^2),\\
 N_p&=2a-4a^3-2x_p-2d_p a^2,\qquad
 P_p=d_p^2+2d_p a+(5a^2-1)/4 .
 \end{aligned}
$$

To check, set $z=x_p\sqrt{1-a^2}/a$, $L=x_p/a^2+p/(1-a^2)-1/(2a)$ for the log derivative of the prefactor, and $C=z'/z-z''/z'$. Then $z'/z=-1/[a(1-a^2)]$ and

$$
 N_p=M(C-2L),\qquad
 -P_p=M[L^2-L'-CL-(z^2+p^2)/(a^2(1-a^2)^2)] .
$$

The differential equation remains valid at any fixed positive threshold $d$ with $x_p$ replaced by $d$ and $d_p$ by $p-d$. We now use $t=(1-s)/(1+s)$ in place of the temporary variable $a$, which again denotes volume.

## Opposite orientations at equal mass

Let $x<y$ have lower and upper gamma tail $a$ respectively, $0<a<1/2$, with common shape $p=k/2$. Use $F_x,F_y$ for the joint probabilities of both coordinates in the respective tails. With gamma density $f_p$ and threshold $d=x,y$, the derivative formulas above give

$$
 \begin{aligned}
 R_d(t)&=2\pi\sqrt{1-s^2}\,F_d'(s),\qquad
 R_d(1)=2\pi T_d^2,\qquad R_d(0+)=\sqrt{2\pi}\,I_d,\\
 T_d&=d f_p(d)/\sqrt p,\qquad I_d=\sqrt d f_p(d).
 \end{aligned}
$$

In volume derivatives $x'=1/f_p(x)$ and $y'=-1/f_p(y)$, whence

$$
          T_d T_d''=-d/p,\qquad
          I_d I_d''=-(d+p-1/2)/(2d).
$$

Therefore $T_x<T_y$ and $I_x>I_y$. Indeed both differences vanish at half volume, and at zero their limits are zero except that $I_x-I_y$ has positive limit at $p=1/2$. At a nonnegative interior maximum of $T_x-T_y$ the second derivative would be positive. For $p>1/2$ a nonpositive interior minimum of $I_x-I_y$ would have negative second derivative. At $p=1/2$ use $I_d=\exp(-d)/\sqrt\pi$.

Thus $R_y/R_x$ starts below one and ends above one in $t$. A single crossing suffices. As $s$ increases the parameter $t$ decreases, so $F_y'-F_x'$ will be positive then negative, and the probabilities agree at both $s=0$ and $s=1$ by independence and identical limiting coordinates.

## Shapes at least one

Let $m$ be the median. The median bounds give $27/100<p-m<1/3$. For $p\ge1$ we have

$$
                    xy<m^2<p^2-1/4 .
$$

The second inequality follows by squaring $m<p-27/100$. For the first, the log ratio of the density of $\log(G_p/m)$ at $r$ and $-r$ is $2pr-2m\sinh r$. It changes from positive to negative just once on the positive ray since $\sinh r/r$ increases. Both sides integrate to one half. Hence the right tail above $r>0$ is strictly smaller than the left tail below $-r$. Taking $r=\log(m/x)$ gives $y<m^2/x$.

Put $A=(x+y)/2$, $e=(y-x)/2$, $c=A-p$, $H=1-t^2$ and

$$
 M=t^2H,\qquad N_d=2t-4t^3-2d+2(d-p)t^2,\qquad
 P_d=(d-p)^2-2(d-p)t+(5t^2-1)/4 .
$$

Now derivatives are in $t$. For $W_d=R_d'/R_d$ the equation gives $M(W_d'+W_d^2)+N_dW_d=P_d$. Let $g=(c-t)/H$, $U_0=W_x+g$, $V_0=W_y-W_x$. Since $N_x-N_y=2(y-x)H$ and $P_y-P_x=(N_x-N_y)g$,

$$
 \begin{aligned}
 U_0'+(W_x-g+N_x/M)U_0&=J/(MH),\\
 V_0'+(W_x+W_y+N_y/M)V_0&=2(y-x)H U_0/M,\\
 J&=H[P_x+N_xg+M(g'-g^2)]\\
 &=p^2-1/4-xy+2At-(e^2+3/2)t^2+3t^4/4 .
 \end{aligned}
$$

Here $J_0=J(0)>0$, $J_1=J(1)=p^2-(A-1)^2=(1-c)(p+A-1)$ and

$$
 J=J_0 H+J_1 t^2+2At(1-t)-\tfrac34 t^2 H .
$$

If $J_1\ge0$, then $J>0$. Indeed $2At(1-t)\ge At^2H$, sufficient when $A\ge3/4$. Otherwise $A>m/2>1/3$, so $J_1+A\ge3A-A^2>3/4$, which suffices as well. If $J_1<0$ then $A>p+1\ge2$, and

$$
                 (J/t^2)'=-2J_0/t^3-2A/t^2+3t/2<0.
$$

In this case $J$ changes just once from positive to negative.

At one the first positive integrating factor is a continuous nonvanishing multiplier times $(1-t)^{(p+A+1)/2}$, using $p+1+(c-1)/2=(p+A+1)/2$. This exponent exceeds one. Even though $U_0=O((1-t)^{-1})$, the product therefore vanishes and the weighted forcing is integrable. The second factor has exponent $p+1$ and $V_0$ is bounded. Integrating each equation from $t$ to one gives the negative of a positively weighted tail integral divided by its integrating factor. By the signs of $J$, $U_0$ has at most the signs negative then positive, and $V_0$ at most positive then negative, allowing a single sign. No zero interval is possible by $J_0>0$. Therefore $R_y/R_x$ can only increase then decrease or be monotone. Its endpoint values force exactly one crossing on an increasing interval. This argument covers every real $p\ge1$ for the joint gamma law.

## The rank-one derivative

At $p=1/2$ use $z=2\sqrt s/(1-s)>0$, $w(z)=\sqrt{1+z^2}-z$ and $D=y-x$. The series gives $I_{1/2}(v)=\sqrt{2/(\pi v)}\sinh v$ for the modified Bessel function. Substitution yields

$$
 \begin{aligned}
 D^{-1}\log(R_y/R_x)&=-1-\sqrt{1+z^2}
       +D^{-1}\log\frac{\sinh(zy)}{\sinh(zx)}=L-1-w,\\
 L=L(z;x,y)&=D^{-1}\log\frac{1-e^{-2zy}}{1-e^{-2zx}}
            =D^{-1}\int_x^y\frac{2z}{e^{2zv}-1}\,dv .
 \end{aligned}
$$

The integrand decreases strictly with $v$ and $z$, so the average decreases in each of $x,y,z$. Moreover

$$
 -\partial_z\log\frac{2z}{e^{2zv}-1}=v+v\coth(zv)-1/z>v .
$$

Thus $-\partial_z\log L>x$. Since $-(\log(1+w))'=w/[(1+w)\sqrt{1+z^2}]<1/(2z^2)$, the ratio $L/(1+w)$ decreases strictly to zero for $z\ge Z_x=1/\sqrt{2x}$. It remains to show $L>1+w$ up to $Z_x$.

When $y\ge3/2$, integrate the lower-tail exponential factor using its value at $x$ and bound the upper-tail power by $y^{-1/2}$. Equal masses give $2\sqrt{xy}<e^{-D}$. If $z\le y$, use $1-e^{-2zy}\ge2zy/(1+2zy)$ and $1-e^{-2zx}\le2zx$ to obtain

$$
 e^{DL}\ge y/[x(1+2zy)]>e^{2D}4y^2/(1+2y^2)>e^{2D}.
$$

If $y<z\le Z_x$ then $2zx\le\sqrt{2x}<e^{-D}/\sqrt{2y}$, and

$$
 e^{DL}>e^D\sqrt{2y}(1-e^{-2y^2})>e^{D+1/2}>e^{D(1+w)} .
$$

Here $\sqrt3(1-e^{-9/2})>e^{1/2}$ and $Dw<D/(2z)<1/2$.

## Interval certificate for the remaining rank-one range

For $y\le3/2$ the median lies between $1/5$ and $23/100$. On the ranges $(j-1)/10\le y\le b=j/10$, $3\le j\le15$, take

$$
 \begin{aligned}
 (n_2,\ldots,n_{15})={}&(23000,16862,11677,8355,6109,4535,3405,\\
                         &2580,1968,1511,1165,902,701,546).
 \end{aligned}
$$

The value $n_2$ records the median upper bound only. For $3\le j\le15$ at $y=j/10$, the paired $x$ is strictly between $n_j/10^5$ and $(n_j+1)/10^5$. Since $x$ decreases in $y$, with the median bound for the first range we have

$$
             l=n_j/10^5<x<(n_{j-1}+1)/10^5=X<b .
$$

Run **node 157R-interval.cjs** in the code directory. It verifies the median bounds, the 13 quantile brackets and the 26 inequalities

$$
             L(2;X,b)>2,\qquad L(1/\sqrt{2l};X,b)>5/4.
$$

With $h(z,v)=1-e^{-2zv}$, test $h(z,b)e^{-r(b-X)}>h(z,X)$ for the lower bound $r$. The code encloses exponentials by dividing the argument by eight, inverting a positive series and squaring three times. The reduced argument is checked to be at most four. After 60 terms the omitted series is bounded by the last retained term by the ratio test. Gamma lower tails use $e^{-x}x^p/\Gamma(p+1)$ times $\sum_{j\ge0}x^j/(p+1)_j$ by integration by parts, bounding the omitted part by the last term once subsequent ratios are below one half. Arithmetic is outward rounded to multiples of $10^{-36}$, with integer square roots and Machin's identity for $\pi$. The code also verifies the exponential inequality used at $y=3/2$.

For $z\le2$ use the first bound and $1+w<2$. For $2\le z\le Z_x$ use $Z_x<1/\sqrt{2l}$ and $w<1/(2z)\le1/4$. Monotonicity in the three arguments gives $L>1+w$ throughout the required range. The crossing follows since $z$ decreases as $t$ increases. Integrating in $s$ as above completes the proof.

Run **node 157R-algebra.cjs** to check the transformed quartic and integrating factor exponent. The differential sign argument itself is analytic.

In the code directory run **node 157M-verify.cjs**. Its exact identities and rational inequalities check the transformed differential equation, the comparison functions, the median endpoint tests and the positive derivative bounds. The special-function limits, sign changes and integration argument are analytic.
