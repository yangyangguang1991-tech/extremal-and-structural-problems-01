# An interval certificate for the binary cube at every scale

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A039

**Certificate theorem.** For the eight forms and their positive integer thresholds defined below, suppose $|K|\le B$ always and $|K|\le(3/4)\sqrt{Befgh}$ whenever all eight ranks lie between $20L/17$ and $17L/10$ for some power of two $L$. Then $5|K|\le11N$. This note isolates the all-scale counting argument for the eleven-fifths estimate. Its conclusion is the same bound as the physical derivation. The physical estimate supplies one possible source of the hypotheses.

## The counting problem

Take four independent nonnegative integer variables $x_1,x_2,x_3,x_4$. A binary mask means the exclusive or of the variables indicated by its set bits, starting with the low bit for $x_1$. In order the eight masks and their positive integer upper thresholds are
$$
1,2,4,7,8,11,13,14,\qquad v=(a,b,c,e,d,f,g,h).
$$
Each label must be strictly less than its threshold. Let $N(v)$ count the admissible quadruples, with $a\le b\le c\le d$, $e\ge c$, and $f,g,h\ge d$. Put $B=abcd$. These order conditions arise by choosing a basis greedily, but the count here needs only the inequalities.

The application to [E27](https://openquantumproblems.com/p/E27) uses the cube representation in [Sierant, Appendix A](https://arxiv.org/pdf/2609.13106#page=20) and the affine basis approach of [Donahue](https://github.com/0thernes/nonlocal-magic-spectral-frontier). Here $K$ can be any complex number subject to the stated inequalities. The assertion is a conditional comparison of two quantities. Verifying the hypotheses for a physical coefficient is a separate step.

[Nie, Theorem 1.1](https://github.com/GhoulRabbit/schmidt-ordering-one-bit/blob/284f78d364387c9c07a0856637855abe99e6cb96/paper.pdf) gives the smaller factor $160/81$ at order two and further bounds at higher integer orders. The purpose of the $11/5$ comparison here is to separate the counting argument from the operator estimates.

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

## A sharper scalar estimate

For the elementary two-block estimate the least value of $(1+5t^2)/(1+t)^3$ on $[0,1/2]$ occurs at $t_0=1-\sqrt{2/5}$, since the derivative has numerator $-5t^2+10t-3$. This gives the stronger constant $(1+5t_0^2)/(1+t_0)^3$ in place of $13/20$ in that estimate. The other interval has lower bound $2/3$, and evaluating the first function at $1/3$ already gives $21/32<2/3$. This optimizes the particular lower envelope only. Equality for the original pair count would additionally require that all the underlying block estimates be sharp at once.

## Finite certificate for the factor eleven fifths

Set $C_*=11/5$. For $c\le L/4$ use $J=4$ in the first scale estimate. For $b\le C/8$ use $J=8$ in the second. Both give $N_0/B>5/11$. Otherwise use $P=512$, $U$ ranging over $512,256,128$ and $V=U,U/2,U/4,U/8$.

Normalize all thresholds by $P/L$. The remaining ranges for $U=PC/L$ and $V=PA/L$ give the boxes
$$
[V,2V]^2\times[U,2U]\times[P,2P].
$$
We retain nondecreasing points. At each node replace lower endpoints by their prefix maxima $l$ and upper endpoints by their suffix minima $u$. This loses no such point. A split label from zero through three specifies a coordinate. Split at the integer floor of the midpoint, checking that it is interior and retaining the shared boundary in both children. Put
$$
B_+=\prod_{j=1}^4u_j,\qquad v_0=(l_1,l_2,l_3,l_3,l_4,l_4,l_4,l_4).
$$
The initial comparison is $N/B\ge N(v_0)/B_+$ by monotonicity and the first-coordinate identity. A leaf marked R checks $C_*N(v_0)\ge B_+$ and finishes by the basis bound.

A leaf H with integer $z$ uses $n=N(v_0)$ and checks
$$
17l_1\ge20P,\quad u_4\le z,\quad 10z\le17P,\quad
225z^4 B_+\le(44n)^2,\quad 5B_+\le11N(v_0^{(j\to z)})
$$
for each of the four separate replacements $j=4,6,7,8$ in one-based order. The first inequality shows that the replacement of the first rank by $A$ cannot have occurred, since $A\le L$. If any nonbasis threshold reaches $z$, monotonicity gives the conclusion from the corresponding count alone. Otherwise all eight ranks are inside the flat-spectrum interval in the original scale. The second assumed inequality gives $5|K|\le(15/4)\sqrt{B_+z^4}\le11n$ in normalized degree-four units. This uses no initial upper bound on the nonbasis ranks.

The verifier reads one preorder tree per box. For every lower bound count, subtract one from each strict integer threshold and read the bits from high to low. Keep the set of masks whose labels still equal their allowed upper prefixes. Each of the sixteen assignments to the next four bits determines all eight label bits. Reject an excess at an active mask, remove any mask that becomes strictly smaller, and add multiplicities at identical states. Induction over bits proves that summing final multiplicities gives exactly $N$. The verifier checks the splits, terminal inequalities and consumption of the tree. Its comparisons use integer arithmetic. The certificate establishes those finite comparisons. The analytic reduction explains why they suffice at all register sizes.

The accompanying tree has twelve roots, $11305$ splits, $8502$ R leaves and $2815$ H leaves. The maximum depth is 27. The smallest first lower endpoint at an H leaf is 604 and the largest cutoff is 870. The program also compares $330$ small ordered quadruples with direct enumeration. The leaf alternatives prove the coefficient bound for arbitrary admissible ranks.
