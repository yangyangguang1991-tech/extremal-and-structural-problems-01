# Independence for three classes of prime-square moduli

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A327

**Result.** Let $p$ be an odd prime, $n=p-1$ and $h=n/2$. All the nonprincipal $L(1,\chi)$ modulo $p^2$ are rationally independent when $n$ is a power of two, twice an odd prime, or four times an odd prime. We do not assume an infinitude of primes of any of these forms. For arbitrary odd $p$,

$$
 d_-(p^2)\ \ge\ h+(p-1)\min\{h,\varphi(n)+c(n)\},\qquad
 c(n)=\begin{cases}2&v_2(n)=2,\\1&\text{otherwise}.\end{cases}
$$

The two extra columns when $n/4$ is odd and greater than one are quartic characters. Their proof does not require $n/4$ to be prime.

By [Kandhil and Rath, Theorems 3 and 5](https://arxiv.org/pdf/2212.00358#page=6), the nonprincipal even values are independent over the algebraic numbers and their rational span meets the span of the odd values only in zero. The even-character independence is due to [M. Ram Murty and V. Kumar Murty, Corollary 7](https://doi.org/10.1016/j.jnt.2011.04.003). The separation of the two spans is Theorem 5 of the cited survey. Thus $d(q)=d_-(q)+N-1$. Here $q\ge3$, $N=\varphi(q)/2$, and $d_-(q)$ and $d(q)$ denote the rational dimensions of the spans of $L(1,\chi)$ for odd and for all nonprincipal characters modulo $q$, respectively.

## Reduction to a family at the prime

Fix an odd prime $p$ and set $q=p^2$, $n=p-1$, $h=n/2$ and $\zeta_d=\exp(2\pi i/d)$. Fix a generator $g$ modulo $p$ and a character $\theta(g)=\zeta_n$. For units put

$$
 Q_p(a)=\frac{a^{p-1}-1}{p}\bmod p,\qquad
 W(a)=\zeta_p^{-Q_p(a)}.
$$

The quotient is additive on products, with $Q_p(1+p)=-1\bmod p$. Thus $W$ has order $p$ and $W(1+p)=\zeta_p$. All odd characters modulo $q$ are $\chi_j=\theta^j W^w$ for odd $j\bmod n$ and $0\le w<p$. The factors have coprime orders, and their products account for all characters.

For an odd character $\chi$ use

$$
 T_\chi=\frac{2q}{\pi i}L(1,\chi)
   =\sum_{a\in(\mathbb Z/q\mathbb Z)^\times}
                \chi(a)\frac{\zeta_q^a+1}{\zeta_q^a-1}.
$$

This follows by summing the symmetric cotangent partial fractions, using $\chi(-a)=-\chi(a)$. For any $s$ coprime to $qn$ and congruent to one modulo $pn$, raising $\zeta_{qn}$ to $s$ fixes the character values and takes $T_\chi$ to $\chi(s)^{-1}T_\chi$ by substitution. Such $s$ run through $1+p\mathbb Z$ modulo $p^2$ by the Chinese remainder theorem. Character orthogonality on that group splits every rational relation into separate relations for each $w$. This is the prime square instance of the argument in [companion note PC-ESP-01-A324](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A324/paper.md).

When $w=0$ the values agree with those at modulus $p$. The same automorphism argument at modulus $p$ allows all units there while fixing $\zeta_n$ since $(p,n)=1$. It separates the characters individually. Dirichlet's nonvanishing theorem gives independence of this block.

Fix $1\le w<p$ and let $a_0=p-w$. For a character $\psi$ put $B_d(\psi)=d^{-1}\sum_{b=1}^d b\psi(b)$. Summing over units $a+pk$ with $1\le a<p$ and $0\le k<p$ gives

$$
 \chi_j(a+pk)=\chi_j(a)\zeta_p^{wk/a},\qquad
 \tau(\chi_j)=\sum_{b=1}^q\chi_j(b)\zeta_q^b
        =p\theta(a_0)^jW(a_0)^w\zeta_q^{a_0}.
$$

The inner sum over $k$ survives only when $1+w/a=0\bmod p$. The analogous sum with $\zeta_q^{bt}$ is $\overline{\chi_j}(t)\tau(\chi_j)$ by substitution for units $t$, and is zero by the inner sum if $p\mid t$. For $z^q=1$ with $z\ne1$, $\sum_{t=1}^q t z^t=qz/(z-1)$. Hence $T_{\chi_j}=2\tau(\chi_j)B_q(\overline{\chi_j})$, using the zero character sum. Divide out the common nonzero factor to obtain columns

$$
 V_j=\theta(a_0)^j B_q(\overline{\chi_j})
     =\sum_{a=1}^{p-1}\theta(a_0/a)^j F_a(w),\qquad
 F_a(w)=\frac{\zeta_p^{wQ_p(a)}}{\zeta_p^{-w/a}-1}.
$$

The last step uses $\sum_{k=0}^{p-1}kz^k=p/(z-1)$ for nontrivial $p$th roots. All divisions in the exponents are modulo $p$.

## First reduction

In $R=\mathbb Z[\zeta_n,\zeta_p]$ put $\delta=\zeta_p-1$. For each unit $u$ modulo $n$ there is a map $\rho_u:R\to\mathbb F_p$ taking $\zeta_n$ to $g^u$ and $\zeta_p$ to one. Indeed the two cyclotomic polynomials vanish at the indicated images, and the products of the power bases form a free integral module basis of this ring by the degree formula for coprime conductors. In particular $\rho_u(\theta(a))=a^u$. We may invert elements with nonzero image.

The ratio $\delta/(\zeta_p^b-1)$ reduces to $1/b$ for $p\nmid b$ by the geometric series. Consequently

$$
   \rho_u(\delta V_j)=-\frac{a_0^{uj}}w
                       \sum_{a\in\mathbb F_p^\times}a^{1-uj}.
$$

This is nonzero precisely for $uj=1\bmod n$. In a primitive integral dependence $\sum_j c_j V_j=0$ multiply by $\delta$ and apply these maps in turn. We obtain $p\mid c_j$ whenever $(j,n)=1$. For such indices $c_j V_j$ already reduces to zero without the multiplier, since $p=\prod_{b=1}^{p-1}(1-\zeta_p^b)$ implies $p/\delta$ reduces to zero even at $p=3$.

## A second reduction

Let $J$ be the set of odd nonunits modulo $n$, and for $j\in J$ put

$$
         U_j=\theta(a_0)^j B_p(\theta^{-j}).
$$

The numerator of $B_p(\theta^{-j})$ reduces to zero for every $u$, as $uj\ne1\bmod n$. The $\varphi(n)$ roots $g^u$ of the cyclotomic polynomial are distinct modulo $p$. A polynomial representative of degree less than $\varphi(n)$ vanishing at all of them has all coefficients divisible by $p$. Thus $U_j$ belongs to $\mathbb Z[\zeta_n]$.

We claim $\rho_u(V_j)=\rho_u(U_j)$ for $j\in J$. For any unit $d\bmod q$, permuting the residues by multiplication by $d$ gives

$$
  (d\psi(d)-1)B_q(\psi)=
       \psi(d)\sum_{b=1}^q\left\lfloor\frac{db}q\right\rfloor\psi(b).
$$

Take a positive representative $d=g$ and use $\psi=\overline{\chi_j}$ and the lift of $\theta^{-j}$. The two left multipliers have the same nonzero reduction $g^{1-uj}-1$. The right sides have equal reductions. Also $B_q(\theta^{-j})=B_p(\theta^{-j})$ by summing over $a+pk$ and using $\sum_a\theta(a)^{-j}=0$. This proves the claim and justifies the reduction without a pole.

Thus any set $S\subset J$ for which $(\rho_u(U_j))_{u,\ j\in S}$ has full column rank can be added to all unit exponents. Otherwise a primitive relation on those columns would have every coefficient divisible by $p$.

Every single column in $J$ can be added. Indeed $U_j\ne0$ by nonvanishing of $L(1,\theta^j)$ and the finite Fourier formula at modulus $p$ above, which follows there by unit substitution and the zero character sum at frequency zero. If all reductions vanished then $U_j/p$ would be integral by the power basis argument. But every conjugate of $U_j$ is bounded in absolute value by $p^{-1}\sum_{a=1}^{p-1} a=(p-1)/2<p$. Its quotient by $p$ cannot be a nonzero algebraic integer, by the norm.

## Two quartic columns

Suppose $n=4d$ with $d>1$ odd. Then $d,3d\in J$. Write $\eta=\theta^d$ and $U_d=\eta(a_0) B_p(\bar\eta)=x+iy$, so $U_{3d}=x-iy$. Integrality in $\mathbb Q(i)$ gives $x,y\in\mathbb Z$. Pairing $a,p-a$ in $p B_p(\bar\eta)$ gives odd integers $2a-p$ times fourth roots of unity. Each of the four character values occurs $d$ times before pairing. After pairing, each coordinate is a sum of $d$ odd integers, hence is nonzero. Multiplication by $\eta(a_0)$ preserves this property. Thus $0<|x|,|y|\le(p-1)/2<p$.

The rows $u=1,-1$ on the two columns give, with $t=g^d\bmod p$,

$$
      \begin{pmatrix}x+ty&x-ty\\x-ty&x+ty\end{pmatrix}.
$$

The determinant $4txy$ is nonzero modulo $p$. This proves the extra two columns. Summing the block bounds proves the stated dimension estimate. For a power of two there are no odd nonunits. For $n=2\ell$ or $4\ell$ with $\ell$ an odd prime, there are one or two respectively, all covered by the proof.

## A separate finite criterion

The identity $Q_p(p-a)=Q_p(a)+1/a\bmod p$ gives $F_{p-a}(w)=-F_a(w)$. Thus $V_j=2\sum_{a=1}^h\theta(a_0/a)^j F_a(w)$. As $j$ runs through the odd exponents, the transformation is invertible over $\mathbb Q(\zeta_n)$ by the Vandermonde determinant on the distinct nodes $\theta(a_0/a)^2$. The fields $\mathbb Q(\zeta_n)$ and $\mathbb Q(\zeta_p)$ are linearly disjoint by the degree formula for coprime conductors. The lists of $F_a(w)$ for nonzero $w$ are conjugate. Consequently rational independence of $F_1(1),\ldots,F_h(1)$ suffices for rational independence of all odd values at $p^2$. The parity theorem then covers all nonprincipal characters. This is a sufficient condition and need not be necessary.

For a prime $L\equiv1\bmod p$ choose $z$ of order $p$ modulo $L$. Full column rank of

$$
               \left(\frac{z^{sQ_p(a)}}{z^{-s/a}-1}\right)_{
                          1\le s\le p-1,\ 1\le a\le h}
$$

suffices. A primitive integral dependence persists under every conjugation, and reduction sending $\zeta_p$ to $z$ preserves all denominators and leaves a nonzero coefficient vector. Thus a full rank reduction precludes a dependence. A failed reduction would be inconclusive.

Run these commands from the code directory.

```
node 162-verify.cjs
node 162-audit.cjs
```

The first program computes ranks for all 167 odd primes through 1000, ending at $997^2=994009$. Its standard output agrees by rows with the supplied CSV. The three structural classes contain 4, 24 and 14 primes respectively. The remaining 125 are also certified by the rank test. Across 37979 columns the largest auxiliary prime is 18899 and no second prime is needed. The program recomputes the quotients with arbitrary precision integers. The other program directly checks the finite Fourier and Gauss sum identities in 1524 character cases for the ten odd primes through 31. See [companion note PC-ESP-01-A328](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A328/paper.md) for a different test over the binary field.

Nothing here proves full rank of the second reduction on all odd nonunits. In particular orbit sums can produce constant columns after summation, so individual nonvanishing is insufficient.
