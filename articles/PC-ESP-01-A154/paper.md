# A larger divisibility interval by interpolation over finite fields

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A154

For multisets $A,B$ of size $n$ let $F_A(X)=\prod_{a\in A}(X-a)$ and similarly for $B$. An ideal Prouhet-Tarry-Escott solution has

$$
                          F_A-F_B=C\ne0 .
$$

In characteristic zero this is equivalent by Newton's identities to equality of the first $n-1$ positive power sums of two distinct multisets. Multiplicities within each side are allowed. No root can occur on both sides. Reflection symmetry about zero means $B=-A$ for odd $n$ and $A=-A$, $B=-B$ for even $n$. We normalize $v_p(p)=1$.

## Statement

Let $n\ge4$. For all integer pairs of size $n$, without a symmetry restriction,

$$
                     n+2\le p\le(34n+40)/27\quad\Longrightarrow\quad p\mid C
$$

for every prime $p$. In fact in this interval no two monic polynomials of degree $n$ splitting over $\mathbb F_p$ differ by a nonzero constant. The method combines two-variable interpolation with prescribed vanishing and the quintic calculation of [companion note PC-ESP-01-A153](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A153/paper.md). The plane curve method of [companion note PC-ESP-01-A155](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A155/paper.md) treats a larger range for large $n$.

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

## The counting constraint

Put $e=5d+1-p$. The upper endpoint assumption reads $7p\ge34d-6$. Write $N_i=\#\{a:|m_a|=i\}$, $A=N_0+N_1$, $z=3d-A$, $q=5d-A-N_2$, $v=\sum_{i\ge4}N_i$. These deficits are nonnegative. The estimate

$$
 2n\ge3p-3N_0-2N_1-N_2+v=3p-9d+q+z+(d-N_0)+v
$$

implies $q+z+v\le7d-p-2$. The only case at seven is $n=5$, already excluded by this bound. Thus $p\ge11$. We have $p>4d+1$ directly for $d\le2$ and by the endpoint inequality for $d\ge3$.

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

## A rational function from the cubic

Use $j=1$, $H=T^3-T$. Thus $\deg D=z$, $\deg W=p-3d+z$ and $\deg L=p-3d+2z-1$. Put

$$
              U=\frac{(9/2)hD^2-L}{H'(h)},\qquad R=U/D^2 .
$$

The identity $1+(9/2)TH=H'(3T^2-2)/2$ and the derivative equation show that $H'(h)$ divides $((9/2)hD^2-L)H(h)$. Since $H$ is squarefree, $U$ is a polynomial. The $L$ term has strictly higher degree in the numerator since $p>4d+1$, so $\deg U=2z-e$ and $\operatorname{ord}_\infty R=e$. A negative polynomial degree here would already be impossible. Substitution gives

$$
 R=\Phi(h)+\frac{(X^p-X)h'}{H(h)^2},
 \qquad \Phi(T)=\frac{3T^2-2}{2H(T)} .
$$

At $m_a=t\in\{\pm2,\pm3,\pm4\}$ we have $H(t)\ne0$ and $D(a)\ne0$ because $W$ and $X^p-X$ both vanish simply. Thus $R(a)=\Phi(t)$ and $R'(a)=\Psi(t)h'(a)$, where

$$
            \Psi(T)=\Phi'(T)-\frac1{H(T)^2}
                    =\frac{-3T^4+3T^2-4}{2H(T)^2}.
$$

## Weighted vanishing

For a polynomial $P(T,Y)$ impose that in $P(t+u,\Phi(t)+\Psi(t)u+w)$ every coefficient of $u^i w^j$ with $i+2j<M$ vanishes. There are $\lfloor(M+1)^2/4\rfloor$ homogeneous linear conditions by summing $M-2j$ for $0\le2j<M$. Substituting $u=h-t$ and $w=R-\Phi(t)-\Psi(t)(h-t)$ gives vanishing to order at least $M$ at each corresponding point, even for a multiple preimage.

For bidegree at most $(r,s)$ and nonzero $P(h,R)$, clearing denominators gives a nonzero polynomial $D^{2s}P(h,R)$ of degree at most

$$
                         rd+2sz+s\max(0,-e) .
$$

All the required zero multiplicities persist.

## First interpolation

Take

$$
 P_1=44100+864Y^2-50280TY-25T^2+14112T^2Y^2 .
$$

For $t=\pm2,\pm3$ the conditions with $M=2$ hold. Indeed $P_1$ and $\partial_TP_1+\Psi(t)\partial_YP_1$ vanish at $(t,\Phi(t))$, by substituting the pairs $(\Phi,\Psi)=(5/6,-5/9),(25/48,-55/288)$ at two and three and using symmetry.

If $e>0$, the unique term with largest pole at infinity is $-25h^2$. If $e<0$, it is $14112h^2R^2$. These coefficients are nonzero for $p\ge11$. If $e=0$, then $p=5d+1$. A zero of the quadratic in $R$ would make its discriminant a square,

$$
                  \Delta(h)=-152409600+38808000h^2+1411200h^4 .
$$

Writing $\Delta(T)=a+bT^2+cT^4$, the prime divisors of $ac$ are among $2,3,5,7$, and those of $b^2-4ac=2366382574080000$ are among $2,3,5,7,97$. The prime 97 is excluded by $p\equiv1\bmod5$. Thus $\Delta$ has four simple roots. Their four disjoint fibers under $h$ have total multiplicity $4d$. If all multiplicities were even, $4d\le2\deg h'=2(d-1)$ since multiplicity $m$ costs at least $m-1$ in the derivative. Hence $\Delta(h)$ cannot be a square in the rational function field.

The degree bound now gives

$$
               2N_2+2N_3\le 2d+4z+2\max(0,-e).
$$

For $x=p-5d>0$ substitute $N_2+N_3=p-3d+z-v$ and $-e=x-1$. This gives $z+v\ge d+1$, whence $q\le d-x-3$. Thus $0<x<d$ and $q<d$, excluded by the following calculation.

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

## Second interpolation and the three exceptional cases

Since $p=5d$ is impossible here, $p<5d$ and $e>0$. Return to the cubic $D,U,R$. Seek $P_2$ of bidegree at most $(6,4)$ with required orders six at $\pm2$, three at $\pm3$ and one at $\pm4$. There are 35 coefficients and at most $2(12+4+1)=34$ conditions, so a nonzero solution exists.

If $d/\gcd(d,e)>4$, the orders $-id+je$ of the monomials $h^iR^j$ are distinct since equality would force $d/\gcd(d,e)$ to divide a difference of exponents $j-j'$ of absolute value at most four. Thus $P_2(h,R)\ne0$. Otherwise $d\le4e\le(4d+52)/7$, so $d\le17$. Trial division with $11\le p<5d$, $7p\ge34d-6$ and the gcd constraint gives exactly $(p,d)=(19,4),(29,6),(43,9)$.

For each prime the following coefficients are ordered by increasing $i$, then $j$, keeping only $i+j$ even. All omitted coefficients vanish.

$$
\begin{array}{c|l}
 19&1,3,8,3,4,17,12,16,10,16,11,4,4,6,9,10,18,1\\
 29&0,4,4,22,21,16,18,2,2,0,7,24,10,15,8,8,1,1\\
 43&35,3,1,11,31,25,20,6,3,2,19,34,9,36,26,32,20,1
\end{array}
$$

Direct expansion verifies all 34 conditions in each row. The coefficients of $T^6$ are $10,8,32$ respectively. Since $e>0$, this is the unique monomial of largest pole order after substitution. Consequently in every case

$$
                         6N_2+3N_3+N_4\le6d+8z .
$$

Add half the first interpolation inequality and use $z=3d-A$. This gives $10A+7N_2+4N_3+N_4\le37d$. Counting each absolute multiplicity separately, with equality in the first comparison for values through four, yields

$$
           6n=3\sum|m_a|\ge13p-10A-7N_2-4N_3-N_4-3N_0\ge13p-40d.
$$

Thus $7p\le34d-6$, opposite to the hypothesis. Equality is impossible by parity.

## Consequences for the local problem

Any ordinary integer pair reduces modulo $p$, forcing divisibility throughout the stated range. The exact minimum over $\mathbb Z_p$ is one. Take $F=\prod_{i=0}^{n-1}(X-i)$ and $G=F-p$. Since $n<p$, the $n$ simple roots of the reduction lift separately. The construction does not establish attainment over the ordinary integers.

## Reproduction

Run in the code directory.

```
node local-74b.cjs
```

The program enumerates the three exceptional parameter pairs and verifies the displayed coefficients, including the leading terms. It multiplies the local expansions retaining weights below the target. Multiplication cannot reduce the weight, so this loses no tested term.
