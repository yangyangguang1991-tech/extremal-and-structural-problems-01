# A 62-digit interval certificate for the critical mass of a constrained equilibrium

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A214

For $A>0$ maximize

$$
          \iint\log|x-t|v(x)v(t)\,dx\,dt-4\int x^2v(x)\,dx
$$

over real-line densities $0\le v\le1$ of mass $A$ and finite second moment. Use the unique maximizer and put

$$
     U(z)=\int\log|z-t|v(t)\,dt,\quad W(z)=U(z)-2\operatorname{Re}(z^2),
     \qquad H=\min_{y\ge0}(W(iy)-2\pi y).
$$

Write $L$ for the equilibrium level, so $v=1$ where $W>L$ on the real axis and $v=0$ where $W<L$, almost everywhere. The critical mass $A_*$ is defined by $H=L$.

**Certified mass.** The equation $H=L$ has a unique solution. With

$$
 A_0=2.73512413510472045520855936839347362945977460429106843944999838
$$

we prove $A_0<A_*<A_0+10^{-62}$. Thus the displayed decimal is a truncation. The calculation concerns the variational problem above. Its role in discrete limits is proved separately in the [quadrature study PC-ESP-01-A213](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A213/paper.md).

## Normalization and earlier formulas

Set $x=As$ and $\rho(s)=v(As)$. This gives unit mass with the same density cap. Dividing the objective by $A^2$ and removing the additive constant $\log A$ gives a quadratic term $-4A\int s^2\rho(s)\,ds$. Thus the parameter in [Levy and Maida, Section 4](https://arxiv.org/pdf/1503.00502#page=18) is $T=8A$. The underlying phase transition is due to [Douglas and Kazakov](https://arxiv.org/abs/hep-th/9305047). We use the established equilibrium and calculate a different threshold involving a saddle off the support.

For $0<A\le\pi^2/8$ the semicircle $v(t)=4\sqrt{(b^2-t^2)_+}/\pi$, $b^2=A/2$, has $W(0)=L$ and vertical derivative $4\sqrt{b^2+y^2}$ at $iy$ by its Cauchy transform $4(z-\sqrt{z^2-b^2})$. Thus $H<L$ since the initial derivative is at most $\pi$.

For $A>\pi^2/8$ write $[-a,a]$ for the saturated interval and $a<|x|<b$ for the two free intervals. Set $k=a/b$ and use the elliptic modulus convention

$$
 K=\int_0^{\pi/2}\frac{d\theta}{\sqrt{1-k^2\sin^2\theta}},\qquad
 E=\int_0^{\pi/2}\sqrt{1-k^2\sin^2\theta}\,d\theta .
$$

Rescaling the endpoints in [Levy and Maida, Lemma 4.7](https://arxiv.org/pdf/1503.00502#page=18) gives

$$
           b=K/2,\qquad a=kb,\qquad A=b(2E-(1-k^2)K).
$$

Write $X=a^2$, $Y=b^2$, $\Delta=Y-X$ and $c=2b(K-E)=2(X+Y)-A>0$. Set $P(z)=(z^2-X)(z^2-Y)$, $R(z)=\sqrt{P(z)}$ with cuts on the free intervals and $R(z)\sim z^2$ at infinity. Thus $R(iy)=-\sqrt{(X+y^2)(Y+y^2)}$. By [their equation (4.12) and Proposition 4.9](https://arxiv.org/pdf/1503.00502#page=27), in the upper half-plane

$$
           F(z)=\int\frac{v(t)}{z-t}\,dt-4z
               =-R(z)\int_{-a}^a\frac{dt}{(z-t)\sqrt{P(t)}} ,
$$

using the positive square root inside the integral.

## The height and its derivative

We first obtain $F'(z)=(c-4z^2)/R(z)$. Differentiate the integral formula, multiply by $R$ and subtract the integral of $\partial_t(\sqrt{P(t)}/(z-t))$, which vanishes. Use

$$
     \frac{P(z)-P(t)}{(z-t)^2}
       -\frac{P'(z)+P'(t)}{2(z-t)}=t^2-z^2 .
$$

The integrals of $1,t^2$ against $dt/\sqrt{P(t)}$ on $[-a,a]$ are $2K/b=4$ and $2b(K-E)=c$ respectively by $t=a\sin\theta$.

In the central interval $f(x)=W'(x)=\operatorname{Re}F(x+i0)$ vanishes at zero by symmetry and at $a$ by continuity from the free interval. The derivative has at most an integrable inverse square-root singularity. Integrating by parts and substituting $t=\sqrt{X-x^2}$ gives

$$
 W(0)-L
   =\int_0^a\frac{x(4x^2-c)}{\sqrt{(X-x^2)(Y-x^2)}}\,dx
   =A\operatorname{arsinh}(a/\sqrt\Delta)-2ab.
$$

Write $p(y)=-\operatorname{Im}F(iy)$ for the derivative of $W(iy)$. It tends to $\pi$ as $y\downarrow0$ by the central density. Thus

$$
     p(y)=\pi+\int_0^y D(t)\,dt,\qquad
     D(t)=\frac{c+4t^2}{\sqrt{(X+t^2)(Y+t^2)}} .
$$

As $D>0$ tends to four, the minimizing height is the unique root of $g(y)=\int_0^y D(t)\,dt-\pi=0$. Integration by parts gives $H-L=W(0)-L-\int_0^{y_*}tD(t)\,dt$. With $s=\sqrt{X+t^2}$ an antiderivative is $2s\sqrt{s^2+\Delta}-A\operatorname{arsinh}(s/\sqrt\Delta)$. The lower endpoint cancels the central excess. Hence for $u=\sqrt{X+y_*^2}$ and $w=\sqrt{Y+y_*^2}$,

$$
                 H-L=A\log\left((u+w)/\sqrt\Delta\right)-2uw .
$$

This identity requires the true saddle. Substitution of an interval known to contain it gives an enclosure, even though equality with the potential difference need not hold at other trial heights.

Put $J=E-(1-k^2)K>0$ by the integrands. Differentiation gives $E'=(E-K)/k$, $K'=J/(k(1-k^2))$, the latter after integration of a total derivative. Hence

$$
    \frac{dA}{dk}=\frac{EJ}{k(1-k^2)}>0,\quad
      X_A=\frac{2X}{4X-c},\qquad Y_A=\frac{2Y}{4Y-c}.
$$

The denominators are $2bJ$ and $2bE$. Substituting in $F'$ gives $\partial_A F'=\partial_z(z/R)$. The expansion $F=-4z+A/z+O(z^{-3})$ fixes the integration constant at zero. Parameter differentiation is valid by fixing the integration domain via $t=a\sin\theta$. Thus $\partial_A p(y)=y/\sqrt{(X+y^2)(Y+y^2)}$. The minimizing height is smooth since $D>0$. The derivative of $W(0)-L$ above is $\operatorname{arsinh}(a/\sqrt\Delta)$. Add the integral of $\partial_A p$ to $y_*$, where the endpoint variation vanishes by stationarity, obtaining

$$
                \frac{d(H-L)}{dA}=\operatorname{arsinh}(u/\sqrt\Delta)>0 .
$$

Two strict opposite signs in this regime now give existence and uniqueness.

## Two interval computations for the same saddle

The following series bounds are for the trial parameters in the certificate. Put $m=k^2$, $p_j=4^{-j}\binom{2j}j$. By the binomial expansions and even sine integrals,

$$
 K=\frac\pi2\sum_{j\ge0}p_j^2m^j,\qquad
 E=\frac\pi2\left(1-\sum_{j\ge1}\frac{p_j^2m^j}{2j-1}\right).
$$

After index 2899 both tails before multiplication by $\pi/2$ are bounded by $p_{2899}^2m^{2900}/(1-m)$ since $p_j$ decreases.

**Derivative integral.** Set $x=y^2/X$, $z=y^2/Y$, verifying $0<z<x<1$. Scale the integration variable by $y$ and expand the two inverse square roots. With $d_j=\sum_{i=0}^j p_i p_{j-i}x^i z^{j-i}$ this gives

$$
           g(y)+\pi=\frac{y}{ab}\sum_{j\ge0}(-1)^j d_j
                 \left(\frac c{2j+1}+\frac{4y^2}{2j+3}\right).
$$

The identity $(1-t)^{-1/2}(1-t)^{-1/2}=(1-t)^{-1}$ gives $d_j\le x^j$. Omitting indices from 530 onward costs at most $(c+4y^2)x^{530}/(1-x)$ before the prefactor.

**Stieltjes transform.** Substitute $iy$ directly in the integral for $F$. Put $h=X/(X+y^2)$ and

$$
 B_j=\frac2\pi\int_0^{\pi/2}\frac{\sin^{2j}\theta}{1-h\cos^2\theta}\,d\theta .
$$

The tangent substitution gives $B_0=1/\sqrt{1-h}$. Multiplying by the denominator gives $(1-h)B_j+hB_{j+1}=p_j$. Using $t=a\sin\theta$ and expanding the remaining elliptic factor gives

$$
 \frac{g(y)}\pi=\frac{\sqrt{(X+y^2)(Y+y^2)}}{by}(1-h)
                           \sum_{j\ge0}p_jm^j B_j-2 .
$$

Since $B_j\le1/(1-h)$ the tail from index 2900 is at most $m^{2900}/((1-h)(1-m))$ before the prefactor. This checks the sign and the factor of $\pi$ without differentiating $F$.

## Reproducing the certificate

Run the following in the code directory with Node.js and BigInt support.

```
node verify-126.cjs
```

Intervals have common denominator $10^{105}$. Positive products and quotients use directed integer rounding. Integer Newton iteration for the square roots is checked by adjacent squares. The Machin formula uses 100 terms of each alternating arctangent series at $1/5$ and $1/239$, enclosing the tail by the first omitted power. For the required logarithm the identity is

$$
    \log r=6\operatorname{artanh}(1/3)
                   +2\operatorname{artanh}((r/8-1)/(r/8+1)).
$$

Each inverse hyperbolic tangent uses 120 terms with tail at most $t^{241}/(1-t^2)$ for these nonnegative arguments. The following decimals are exact inputs.

```
k1 = 0.9667391837582572284185645106340878451672226675269365483531022606354
k2 = 0.9667391837582572284185645106340878451672226675269365483531022606554
y1 = 1.1308966152526919368284582007961100437427542356026794814845501492345
y2 = 1.1308966152526919368284582007961100437427542356026794814845501492745
```

The program encloses $g$ and $g/\pi$ by the two routes, checks overlap after rescaling and requires strict signs separately. The following wider enclosures are in units of $10^{-65}$.

$$
 \begin{array}{c|ccc}
       &g(y_1)&g(y_2)&H-L\\\hline
 k_1&(-11.75,-11.74)&(0.78,0.79)&(-41,-17)\\
 k_2&(-0.83,-0.82)&(11.69,11.70)&(17,41)
 \end{array}
$$

Each actual saddle lies in $(y_1,y_2)$. Substituting this whole interval into the height formula gives the last column. The mass check and monotonicity yield

$$
                    A_0<A(k_1)<A_*<A(k_2)<A_0+10^{-62}.
$$

The certificate requires no accuracy guarantee for the numerical method that suggested the trial parameters.
