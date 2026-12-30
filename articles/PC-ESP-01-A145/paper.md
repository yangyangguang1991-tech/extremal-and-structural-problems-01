# Separating repeated roots at fixed levels and testing symmetric dyadic lifts

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A145

For multisets $A,B$ of size $n$ let $F_A(X)=\prod_{a\in A}(X-a)$ and similarly for $B$. An ideal Prouhet-Tarry-Escott solution has

$$
                          F_A-F_B=C\ne0 .
$$

In characteristic zero this is equivalent by Newton's identities to equality of the first $n-1$ positive power sums of two distinct multisets. Multiplicities within each side are allowed. No root can occur on both sides. Reflection symmetry about zero means $B=-A$ for odd $n$ and $A=-A$, $B=-B$ for even $n$. We normalize $v_p(p)=1$.

## Scope

There are two separate questions. Can a pair with repeated roots be resolved without changing the difference at all? Can the dyadic constructions be checked coefficient by coefficient beyond the valuation of that difference? The first question admits a uniform argument over each local field $\mathbb Q_p$. The second is treated by two finite computations at the prime two.

For background on the simple-root case see [Crane and Kopp, p. 25](https://www.lms.ac.uk/sites/lms.ac.uk/files/files/NLMS_492_for_web.pdf#page=25). [Coshida (Lemma 5)](https://hexagonmath.org/pdf/2612.03780v3#page=4) gives a quantitative lifting bound for eleven distinct integer roots under a constant perturbation. Here a common perturbation separates multiple roots while preserving the difference. The interpolation below also appears in [companion note PC-ESP-01-A142](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A142/paper.md), which applies it to simultaneous realization over several completions. It is the same lemma in both papers.

## Separating repeated roots at fixed difference

Work over $\mathbb Z_p$ and let $F,G$ be monic split polynomials of degree $n$ with $F-G=C\ne0$. Both can be made simply split by one arbitrarily small common perturbation of degree at most $n-2$. This preserves the constant difference. It can also preserve a specified reflection $X\mapsto b-X$ with $b\in\mathbb Z_p$ when both even-degree polynomials are invariant or the odd-degree polynomials are interchanged up to a minus sign.

For each distinct root $r$ let $H_r$ be its polynomial, $e_r$ its multiplicity and $U_r(X)=H_r(X)/(X-r)^{e_r}$. There are no shared roots. The common nonzero derivative is divisible by the product of all $(X-r)^{e_r-1}$, so $M=\sum_r(e_r-1)\le n-1$. If $M=0$ there is nothing to do.

At each repeated root choose $e_r$ distinct $p$-adic integers $\xi_{r,j}$ of sum zero, for instance consecutive opposite pairs starting at one with zero added for odd length. They need not be distinct after reduction. For $\delta=p^N$ put

$$
 T_{r,N}=U_r(X)\left(\prod_j(X-r-\delta\xi_{r,j})-(X-r)^{e_r}\right).
$$

The coefficients are $O_p(\delta^2)$, meaning bounded by a constant times $|\delta|_p^2$ in absolute value. Interpolate over $\mathbb Q_p$ by the Chinese remainder theorem, choosing the unique $Q_N$ of degree less than $M$ with

$$
               Q_N\equiv T_{r,N}\pmod{(X-r)^{e_r-1}}\qquad(e_r\ge2).
$$

This is a fixed linear map from coefficient data, so $Q_N$ also has coefficients $O_p(\delta^2)$ even if its interpolation matrix has denominators. For large $N$ these are integral. Division of the discrepancy by the fixed monic power preserves this estimate. Hence coefficientwise

$$
 \delta^{-e_r}(H_r+Q_N)(r+\delta t)
       =U_r(r+\delta t)\prod_j(t-\xi_{r,j})+O_p(\delta).
$$

The unconstrained term at order $e_r-1$ contributes only $O_p(\delta)$ after scaling. For a simple root use $\xi_{r,1}=0$ and the same estimate follows directly. Each limit has distinct simple roots at the chosen points. Clear any bounded denominators by a fixed scalar. At each point the value tends to zero while the derivative tends to a nonzero limit, so Hensel's inequality gives a root arbitrarily nearby. The neighborhoods can be made disjoint. Scaling back separates the clusters at different old roots, producing all $n$ roots per polynomial and preserving closeness with multiplicity.

For $\iota(X)=b-X$, choose the lists at reflected roots as negatives of one another, with a symmetric list at a fixed point. Then $T_{\iota(r),N}(\iota(X))=(-1)^n T_{r,N}(X)$. Uniqueness of the interpolant gives $Q_N\circ\iota=(-1)^n Q_N$. No averaging by two is needed, even when $p=2$ and $b/2$ is outside $\mathbb Z_2$. The same derivative budget and interpolation work for any finite set of distinct split levels $H-c_i$ of a monic polynomial $H$.

## Several levels and a constraint on the perturbation

More generally let $c_1,\ldots,c_s\in\mathbb Z_p$ be distinct and let all $H-c_i$ split. Then $\sum_i(n-\#\{\text{distinct roots of }H-c_i\})\le n-1$. Indeed, no critical point can belong to two different levels. Using all the roots together in the preceding interpolation keeps every level fixed and also preserves every coefficient in degrees $M$ through $n$. The perturbation may be taken over a finite extension of $\mathbb Q_p$ as well, using powers of its uniformizer in place of $p^N$. Characteristic zero ensures that the derivative bound still holds.

For a concrete limitation, take $H(X)=X^n$ and include the level zero. It consumes the entire derivative budget. The degree restriction $\deg Q_N<n-1$ fixes the coefficient of $X^{n-1}$, hence the sum of roots. The vanishing sum of the chosen local offsets is precisely what allows this restriction without leaving an error of order one in the scaled polynomial.

## Dyadic test design

The algorithms below test the centered construction in [companion note PC-ESP-01-A144](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A144/paper.md). They allow repeated roots throughout. In particular, their success does not certify the interpolation argument above. For the input define $k(1)=k(2)=0$, $k(3)=k(4)=2$, $k(5)=4$ and $k(n)=j+k(j)$ for $j=\lceil n/2\rceil$ thereafter. The starting exponent is one in size one, zero in size two, $k(n)$ in larger odd sizes and

$$
 k(n)+1+{\bf1}_{\{\text{odd part of }n\in\{1,5\}\}}
$$

in larger even sizes. For $1\le n\le40$ test this exponent and the next two, omitting exponent one at size two. For each exponent $h$ use $C=2^h u$ with $u=1,3,5,7$. The first implementation computes the even starting exponents recursively. The second uses the odd part directly.

The construction uses paired balls related by reflection and at most one final centered configuration. On a representative ball, factor the outside roots out of the first polynomial after rescaling. Write the resulting normalized outside factor as $U$. For ordinary terminals of size one, two or four the local test is $Uf\equiv u\bmod g$, with monic factors $f,g$ on the two sets of normalized roots. The total valuation extracted on each path must equal $h$. A centered odd singleton is set by $2F_A(0)=C$. A fixed odd branch uses the value at a reflected root and, in size four, its first derivative. The even central pair solves for the two squares. The tests independently construct the integer representatives and verify the resulting global identity to finite precision.

## Reproduction and limits

Run both commands in the code directory with assertions enabled.

```
node local-70c.cjs
python dyadic-precision.py
```

The first program performs fourteen simultaneous updates at thirteen local bits. It checks sizes, reflection, path valuations and all coefficients modulo $2^{13}$. A separate integer product at zero in odd degree or at a second-color root in even degree checks the relative modulus $2^{h+13}$ at one point. For $h\ge13$ the low-precision coefficient test cannot distinguish the target from zero.

The Python program uses unbounded integers. For ordinary terminals of sizes two and four it performs three updates modulo eight and then adds one bit per update. For a singleton it evaluates the outside factor directly at the full auxiliary precision. For the central square it lifts a square root by successive bits, and for a fixed quartic it uses Newton iteration after dividing the root variable by two. It then forms both complete polynomials over the ordinary integers by multiplying all linear factors. For every $0\le j\le n$ it checks

$$
       [X^j]\,(F_A-F_B)-{\bf1}_{j=0}2^hu\equiv0\pmod {2^{h+13}}.
$$

Both runs give 476 cases. The second reports a precision range of 13 to 56 bits. These are two implementations of one construction, with a finite set of units and sizes. They neither establish convergence at arbitrary precision nor imply a solution over the ordinary integers.
