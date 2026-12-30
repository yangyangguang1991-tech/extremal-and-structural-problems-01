# A divisibility interval for ideal Prouhet-Tarry-Escott constants from two derivative identities

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A153

For multisets $A,B$ of size $n$ let $F_A(X)=\prod_{a\in A}(X-a)$ and similarly for $B$. An ideal Prouhet-Tarry-Escott solution has

$$
                          F_A-F_B=C\ne0 .
$$

In characteristic zero this is equivalent by Newton's identities to equality of the first $n-1$ positive power sums of two distinct multisets. Multiplicities within each side are allowed. No root can occur on both sides. Reflection symmetry about zero means $B=-A$ for odd $n$ and $A=-A$, $B=-B$ for even $n$. We normalize $v_p(p)=1$.

## Statement

For $n\ge4$ and any prime $p$ we prove the implication

$$
               n+2\le p\le(11n+13)/9\qquad\Longrightarrow\qquad p\mid C
$$

for integer solutions without any symmetry assumption. In fact no split monic pair over $\mathbb F_p$ has a nonzero constant difference in this range. Put $d=p-n-1$, $y=11d-2p-2$. The same exclusion holds when $p\ge11$, $5d<p$, $y>0$ and

$$
                  d>6y+12,\qquad d+2y-12+y^2<2p .
$$

For large $p$ these inequalities hold throughout $0<y\le\sqrt p$ since $d=(2p+2+y)/11$. The interval contains $59$ and $61$ at $n=49$. The interpolation argument in [companion note PC-ESP-01-A154](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A154/paper.md) reuses the quintic calculation and the curve method in [companion note PC-ESP-01-A155](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A155/paper.md) gives a larger general interval. This paper isolates a proof by univariate identities.

The multiplicity polynomial is due to [Rees and Smyth](https://doi.org/10.1007/BFb0084888). We use the explicit statements in [Coppersmith, Mossinghoff, Scheinerman and VanderKam, Proposition 2.1 and Lemma 2.1](https://arxiv.org/pdf/2304.11254#page=5), including the general interval $n+2\le p<(7n+9)/6$. See also [Caley, Chapter 4](https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/15979d95-3eb1-42e3-8101-ef89e4e9bbbe/content#page=35) and [Mossinghoff, p. 4](https://arxiv.org/pdf/2612.08505#page=4). Earlier computations cover individual primes beyond that general range. The [Chebyshev bound of Niedbala Giraudin](https://hexagonmath.org/pdf/2611.00618v1) concerns the size of the constant under real splitting.

## The multiplicity polynomial

Suppose two monic split polynomials $F,G$ over $\mathbb F_p$ have degree $n$ with $n+2\le p$ and $F-G=C\ne0$. Write $d=p-n-1$ and take the signed multiplicities as ordinary integers,

$$
 m_a=\operatorname{ord}_a F-\operatorname{ord}_a G,\qquad
                \sum_a m_a=0,\qquad\sum_a |m_a|=2n .
$$

The absolute sum uses disjointness. Define

$$
 h(X)=-(X^p-X)\left(\frac{F'}F-\frac{G'}G\right)
        =\frac{C(X^p-X)F'}{FG}.
$$

The logarithmic derivatives have at most simple poles, all rational. Since $(X^p-X)'=-1$, this is a polynomial with $h(a)\equiv m_a\bmod p$. Its degree is exactly $d$ because $n<p$. Thus each specified integer multiplicity occurs at most $d$ times.

## Exact counting identity

Let $N_i$ count positions with $|m_a|=i$. Put $z_0=d-N_0$, $z_i=2d-N_i$ for $i=1,2$, $q=z_0+z_1+z_2$, $v=\sum_{i\ge4}N_i$, and $g=\sum_a(|m_a|-4)_+$. All are nonnegative. Starting with three per position gives

$$
 \begin{aligned}
 2n&=3p-9d+3z_0+2z_1+z_2+v+g,\\
 7d-p-2&=q+2z_0+z_1+v+g .
 \end{aligned}
$$

At $p=7$ only $n=5$ needs attention and the left side is negative. Henceforth $p\ge11$. The main upper bound means $y\le0$, so $5d<p$ here as in the additional range.

## A derivative identity

For the indicated integers $j$ use

$$
 H(T)=\prod_{i=-j}^j(T-i),\qquad W(X)=\prod_{a:\,|m_a|>j}(X-a).
$$

The product $H(h)W$ vanishes on the field, so $H(h)W=(X^p-X)D$ for some nonzero $D$ of degree $(2j+1)d+\deg W-p$. Differentiate, multiply by $D$ and eliminate $X^p-X$. With $L=DW'-WD'$ this gives

$$
              H'(h)h'DW+LH(h)+D^2=0 .
$$

The degree of $L$ is at most $\deg W+\deg D-1$, with equality when the degree difference is nonzero modulo $p$. No coprimality of $W$ and $H(h)$ is assumed.

For reduction modulo $H'(h)$ write each polynomial as $\sum P_i h^i$ by successive division, with $\deg P_i<d$. These expansions are unique by the disjoint degree ranges. Reduce $T^iH(T)$ modulo $H'(T)$ and then substitute $T=h$. The resulting remainder has degree less than $\deg H'(h)$, so a vanishing congruence forces each coefficient in the expansion to vanish.

## The septic calculation

Set $j=3$. Then $H=T^7-14T^5+49T^3-36T$, $\deg W=v$ and $\deg D=7d-p+v$. We claim $\deg L<3d$ and $\deg D^2<4d$ cannot hold together. If they do, write $L=L_0+L_1h+L_2h^2$. The remainders for $H,TH,T^2H$ modulo $H'$ are

$$
\begin{aligned}
 R_0&=-4T^5+28T^3-(216/7)T,\\
 R_1&=-12T^4+(372/7)T^2-144/7,\\
 R_2&=-12T^5+(372/7)T^3-(144/7)T .
\end{aligned}
$$

The coefficients of $h^5,h^4$ give $L_0=-3L_2$, $L_1=0$. Keeping the sign in $D^2=-LH(h)\bmod H'(h)$ gives the polynomial equality

$$
                D^2=L_2(3R_0(h)-R_2(h))
                   =L_2\big((216/7)h^3-72h\big).
$$

Over the algebraic closure $T(T^2-7/3)$ has three distinct roots. Their fibers under $h$ are disjoint with total multiplicity $3d$. A point of multiplicity $b$ consumes at least $b-1$ degrees of $h'$. Replacing $b$ by its parity loses at most $2(b-1)$, hence at least $3d-2(d-1)=d+2$ points have odd multiplicity. Each must be a root of the nonzero $L_2$, impossible since $\deg L_2<d$.

If $p\ge6d$ then $v\le7d-p-2\le d-2$, giving both forbidden degree bounds. Thus $0<x=p-5d<d$. If $v<x$ then $\deg D=2d-x+v<2d$ and $\deg L\le\deg D+v-1<3d$, again impossible. Consequently $v\ge x$.

## The quintic calculation

For $j=2$ take $H=T^5-5T^3+4T$ with the corresponding $W,D,L$. Write $x=p-5d$, $q=\deg D$, so $\deg W=x+q$. We show that $0<x<d$ forces $q\ge d$.

Otherwise $\deg L=x+2q-1<3d$ and $\deg D^2<2d$. Expand $L=L_0+L_1h+L_2h^2$ as above. The three remainders for $H,TH,T^2H$ modulo $H'$ are

$$
 -2T^3+\frac{16}5T,\qquad -\frac{14}5T^2+\frac85,\qquad
 -\frac{14}5T^3+\frac85T .
$$

In $LH(h)+D^2\equiv0\bmod H'(h)$ the coefficients of $h^3,h^2$ give $L_0=-7L_2/5$, $L_1=0$. Hence

$$
             L=L_2(h^2-7/5),\qquad D^2=(72/25)L_2 h .
$$

The factor $L_2$ is nonzero, so $\deg L-\deg D^2=d$, in contradiction with $x-1<d$.

## Endpoint and further range

Here the quintic degree $q$ is the same $q$ as in the count, since $\deg W=p-5d+q$ for that choice of $j$. Put $a=q-d$, $b=v-x$, both nonnegative. The counting identity becomes

$$
                   y=a+2z_0+z_1+b+g\ge0 .
$$

It remains to exclude equality and the indicated positive range. Put $M_2=\sum m_u^2$. Since $2d<p-1$, summing $h^2$ on the field gives zero. Parity gives $M_2\equiv\sum m_u\equiv0\bmod2$, so $2p\mid M_2$. Write $e_u=(|m_u|-4)_+$. Since $N_3=q-b$ we get

$$
\begin{aligned}
 M_2&=(2d-z_1)+4(2d-z_2)+9(q-b)+16(x+b)+8g+\sum e_u^2,\\
 M_2-4p&=d-6y-12+5a+4z_0+3z_1+7b+8g+\sum e_u^2 .
\end{aligned}
$$

Using $\sum e_u^2\le g^2\le y^2$ gives

$$
             d-6y-12\le M_2-4p\le d+2y-12+y^2 .
$$

For $y=0$ the difference is $d-12$, of absolute value below $2p$. Equality to zero forces $d=12$, $p=65$, impossible for a prime. In the additional range the difference is strictly between zero and $2p$, also impossible.

## Consequences for the local problem

Any ordinary integer pair reduces modulo $p$, forcing divisibility throughout the stated range. The exact minimum over $\mathbb Z_p$ is one. Take $F=\prod_{i=0}^{n-1}(X-i)$ and $G=F-p$. Since $n<p$, the $n$ simple roots of the reduction lift separately. The construction does not establish attainment over the ordinary integers.

## Reproduction

In the code directory run

```
node local-74.cjs
```

The program verifies the six remainders by integer long division after clearing denominators. It checks both signed combinations producing the square identities. For primes from seven to below 10000 it counts 1051758 covered parameter pairs, including 223542 in the main interval beyond the general Rees-Smyth interval and 9145 in the extra range. This counts parameters only, without a claim of historical novelty for each individual pair.
