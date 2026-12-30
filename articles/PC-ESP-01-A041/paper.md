# An iterative interval certificate for plane constraints

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A041

**Certificate theorem.** The basis bound and four plane inequalities below imply $32|K|\le63N$ at every set of integer ranks. We organize the proof around the first-coordinate reduction and the rule for raising several lower bounds at once. This certifies the same ratio as the five-projection argument. Only the listed inequalities are needed for the counting theorem.

## The counting problem

Take four independent nonnegative integer variables $x_1,x_2,x_3,x_4$. A binary mask means the exclusive or of the variables indicated by its set bits, starting with the low bit for $x_1$. In order the eight masks and their strictly positive upper thresholds are
$$
1,2,4,7,8,11,13,14,\qquad v=(a,b,c,e,d,f,g,h).
$$
Each label must be strictly less than its threshold. Let $N(v)$ count the admissible quadruples, with $a\le b\le c\le d$, $e\ge c$, and $f,g,h\ge d$. Put $B=abcd$. These order conditions arise by choosing a basis greedily, but the count here needs only the inequalities.

The application to [E27](https://openquantumproblems.com/p/E27) uses the cube representation in [Sierant, Appendix A](https://arxiv.org/pdf/2609.13106#page=20) and the affine basis approach of [Donahue](https://github.com/0thernes/nonlocal-magic-spectral-frontier). Here $K$ can be any complex number subject to the stated inequalities. The assertion is a conditional comparison of two quantities. Verifying the hypotheses for a physical coefficient is a separate step.

[Nie, Theorem 1.1](https://github.com/GhoulRabbit/schmidt-ordering-one-bit/blob/284f78d364387c9c07a0856637855abe99e6cb96/paper.pdf) gives $160/81$ in the physical problem. His Lemma 4.1 and Proposition 4.2 explain the origin of the projection bounds. Our counting argument takes the four displayed inequalities as hypotheses and derives $63/32$.

## Form of the assumptions

For $r=(a,b,c,d)$ write $t=(h,g,f,e)$, so $t_i$ corresponds to the mask complementary to the $i$th coordinate. For positive $x$ select a power of two $L\le x\le2L$. Put
$$
G(x)=\frac12+\frac{x}{4L}\left(1+\left(\frac{2L-x}{x}\right)^5\right),\qquad
\Gamma(x)=x^3G(x),\qquad \lambda(x)=G(x)/x .
$$
We assume $|K|\le B$ and each inequality
$$
(|K|/B)^4\le\Gamma(t_i)\prod_{j\ne i}\lambda(r_j),\qquad i=1,2,3,4 . \tag{1}
$$
Both functions match at powers of two. The product on the right is scale invariant under simultaneous multiplication by powers of two. The function $\lambda$ is decreasing term by term. For $s=x/L$, differentiation of $4\Gamma(Ls)/L^3=2s^3+s^4+(2-s)^5/s$ gives $6s^2+4s^3-5(2-s)^4/s-(2-s)^5/s^2\ge4$ on $[1,2]$. Thus a lower endpoint can be used for $r_j$ and an upper endpoint for $t_i$ to bound the right hand side from above.

## Reduction to comparable scales

Let $N_0=N(a,b,c,c,d,d,d,d)\le N(v)$. All thresholds are strict. For positive integers $z$ let $Q(z)$ be the greatest power of two at most $z$. Put $A=Q(b)$, $C=Q(c)$ and $L=Q(d)$. The count scales by sixteen when all thresholds double, since each of four variables has a new free low bit. We extend the count to dyadic rational thresholds by clearing powers of two and dividing by the fourth power of the same scale. This is well defined and preserves coordinatewise monotonicity.

For $m=q(1+t)$, $q=Q(m)$ and $0\le t<1$, put $I_m(v)=|\{x<m:x\oplus v<m,\ x\ge0\}|$ for integer labels. If $v<q$, the full lower block survives and inclusion-exclusion on the upper block gives $I_m(v)\ge q\max(1,2t)$. If $q\le v<2q$ the blocks exchange and $I_m(v)=2qt$. Suppose $v$ is the sum by exclusive or of two independent integers uniform on initial intervals of lengths at most $m$, allowing a constant zero. Each upper-block probability is at most $t/(1+t)\le1/2$. The probability of exactly one upper block is at most $2t/(1+t)^2$ by monotonicity in the two probabilities. For $t\ge1/2$ we obtain $\mathbb E I_m/m\ge2/3$. Otherwise the ratio is at least $(1+5t^2)/(1+t)^3\ge13/20$, because
$$
20(1+5t^2)-13(1+t)^3\ge7-39t+(109/2)t^2>0.
$$
The quadratic has discriminant $-5$.

For an integer power of two $J$, if $c\le L/J$, apply this bound with $m=c$ and the first two variables. There are at least $13abc/20$ ways to meet the first four masks. Take the fourth variable in complete blocks of length the least power of two at least $c$. Adding the earlier labels cannot leave a block. There are at least $J$ full blocks, so
$$
N_0/B\ge (13/20)J/(J+1).
$$
If $b\le C/J$, round $c,d$ down to multiples $c',d'$ of the least power of two at least $b$. Each retains fraction at least $J/(J+1)$. Choose $x_1,x_2$ freely below $a,b$, $x_3<c'$ and require $x_4,x_4\oplus x_3<d'$. The low shifts by $x_1,x_2$ preserve those complete blocks. Apply the pair estimate at $m=d'$ with $v=x_3$. This gives
$$
N_0/B\ge(13/20)(J/(J+1))^2.
$$

## Small first coordinate

For $a\le A$ the ratio $N_0/a$ is independent of $a$. Fix the high parts of all four variables in blocks of length $A$, so the first high part is zero. Discard an impossible assignment. Among the other seven constraints only those whose high part equals the threshold quotient can require a low-bit check. Their binary forms cannot span the first coordinate. A minimal representation would be independent and have at most four terms, and its length would be odd because all masks have odd weight. No other singleton is that coordinate. Three terms without the fourth coordinate have thresholds $b,c,c$. If the fourth coordinate occurs, exactly two terms contain it and both have threshold $d$, while the remaining threshold is $b$ or $c$. In either case the exclusive or of the three high threshold quotients is nonzero, contradicting the zero first high part.

Linear algebra now gives a direction with first coordinate one annihilated by every active mask. Translating individual low bits in this direction pairs the solutions for any two first labels below $A$. Thus in the ratio $N_0/B$ we may use $a'=\max(a,A)$ and replace the corresponding factor of $B$ as well.

There is also a version for varying other thresholds. If $a\le L$ and all seven others are in $[L,2L]$, then $N(v)/a$ is independent of $a$. Fix the one high bit of each variable at scale $L$. The first bit is zero. A constraint requiring a low-bit test has high label one. Adding the high-bit vector to the all-ones vector gives a direction with first coordinate one and value zero on all such masks, since they have odd weight. A bound $2L$ is automatic and a bound $L$ with high label one is impossible. The same translation proves the assertion.

## Certificate for the ratio below two

Use $C_*=63/32$. For $c\le L/4$ and $b\le C/8$ the two scale tests with $J=4,8$, respectively, give lower bounds exceeding $32/63$. Either condition suffices. Otherwise set $P=512$ and use $U=512,256,128$ with $V=U,U/2,U/4,U/8$ at each $U$.

Normalize all thresholds by $P/L$. The remaining ranges for $U=PC/L$ and $V=PA/L$ give the boxes
$$
[V,2V]^2\times[U,2U]\times[P,2P].
$$
We retain nondecreasing points. At each node replace lower endpoints by their prefix maxima $l$ and upper endpoints by their suffix minima $u$. This loses no such point. A split label from zero through three specifies a coordinate. Split at the integer floor of the midpoint, checking that it is interior and retaining the shared boundary in both children. Put
$$
B_+=\prod_{j=1}^4u_j,\qquad v_0=(l_1,l_2,l_3,l_3,l_4,l_4,l_4,l_4).
$$
The initial comparison is $N/B\ge N(v_0)/B_+$ by monotonicity and the first-coordinate identity. A leaf marked R checks $C_*N(v_0)\ge B_+$ and finishes by the basis bound.

## Updating nonbasis thresholds

At a P leaf allow several rounds of increases to the four nonbasis lower bounds, initially $(l_4,l_4,l_4,l_3)$ in $t$ order. A zero in a round leaves that component unchanged. Let $v$ denote the current eight bounds in mask order. Every surviving point satisfies $N/B\ge N(v)/B_+$. For the first count we proved this above. For later counts we require $l_1\ge P$. If a first-coordinate replacement took place, this forces $A=L$ and $a'=l_1=P$ in normalized units. First lower the remaining seven bounds to the certificate values, all in $[P,2P]$. The second translation identity then justifies replacing the first rank in numerator and denominator. Enlarging the denominator to $B_+$ is safe. These reductions never require an upper bound on the actual nonbasis ranks.

Put $T=C_*N(v)/B_+$. If $T\ge1$ the basis bound finishes the proof. Otherwise, for each proposed increase to $z_i$ with $z_i\le2P$, check
$$
\Gamma(z_i)\prod_{j\ne i}\lambda(l_j)\le T^4.
$$
If the actual $t_i$ is at most $z_i$, monotonicity in (1) proves $|K|/B\le T$ and that point is covered. Other points have $t_i>z_i$, so using $z_i$ as a lower bound is conservative. When $l_1=P$ the verifier permits only $i=1$, avoiding use of a possibly enlarged first basis rank in the product. Every change within one round is tested against the same old count. After each round recompute $N(v)$ before continuing.

After the last round the verifier requires $C_*N(v)\ge B_+$. All leaves therefore establish $|K|\le C_*N$.

The verifier reads one preorder tree per box. For every lower bound count, subtract one from each strict integer threshold and read the bits from high to low. Keep the set of masks whose labels still equal their allowed upper prefixes. Each of the sixteen assignments to the next four bits determines all eight label bits. Reject an excess at an active mask, remove any mask that becomes strictly smaller, and add multiplicities at identical states. Induction over bits proves that summing final multiplicities gives exactly $N$. The verifier checks the splits, terminal inequalities and consumption of the tree. Its comparisons use integer arithmetic. The certificate establishes those finite comparisons. The analytic reduction explains why they suffice at all register sizes.

Here $29271$ splits give $29283$ leaves, including $17250$ R and $12033$ P leaves. The $32331$ rounds use $85022$ nonzero updates. Of the P leaves, $2021$ have first lower endpoint 512. There are at most seven rounds per leaf.
