# Baker’s dimension problem for general moduli

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W326 · First edition

A collision estimate for a fixed prime enters the induction over general moduli. The intermediate rate may depend on the prime and the words under consideration.

## Scope of the combined argument

A defect of size $o(\varphi(q))$ may still be positive infinitely often. This argument alone cannot establish exact independence at every prime power. At the prime two the principal-unit subgroup used in the proof begins modulo four.

## Articles and computations

The notation and programs in the main text follow A326. Each article below links to its complete argument, sources and reproduction instructions.

- [A326 · Asymptotically full dimension in Baker's problem over all moduli](../../articles/PC-ESP-01-A326/README.md) · [Full text](../../articles/PC-ESP-01-A326/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A326/code/README.md)
- [A325 · Baker's dimension problem at high powers of a fixed prime](../../articles/PC-ESP-01-A325/README.md) · [Full text](../../articles/PC-ESP-01-A325/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A325/code/README.md)

## Main text

**Theorem.** Along the full sequence of integers $q\to\infty$,

$$
   \lim\frac{d_-(q)}{\varphi(q)/2}
    =\lim\frac{d(q)}{\varphi(q)-1}=1 .
$$

The maximum number of independent rational relations is $o(\varphi(q))$. The statement allows exceptional moduli with nonzero defects. It gives neither an effective rate nor a proof of independence at every modulus. The fixed prime argument in [companion note PC-ESP-01-A325](../../articles/PC-ESP-01-A325/paper.md) is included here so that both alternatives of the proof can be checked together.

By [Kandhil and Rath, Theorems 3 and 5](https://arxiv.org/pdf/2212.00358#page=6), the nonprincipal even values are independent over the algebraic numbers and their rational span meets the span of the odd values only in zero. The even-character independence is due to [M. Ram Murty and V. Kumar Murty, Corollary 7](https://doi.org/10.1016/j.jnt.2011.04.003). The separation of the two spans is Theorem 5 of the cited survey. Thus $d(q)=d_-(q)+N-1$. Here $q\ge3$, $N=\varphi(q)/2$, and $d_-(q)$ and $d(q)$ denote the rational dimensions of the spans of $L(1,\chi)$ for odd and for all nonprincipal characters modulo $q$, respectively.

## Cotangent rows

Set $G=(\mathbb Z/q\mathbb Z)^\times$, $M=\varphi(q)=2N$, $m=\operatorname{lcm}(q,M)$ and $U=(\mathbb Z/m\mathbb Z)^\times$. Use $\zeta_a=\exp(2\pi i/a)$. For an odd character the symmetric partial fractions for the cotangent give

$$
 \alpha_\chi=\frac{L(1,\chi)}{2\pi i}
   =\frac{1}{4q}\sum_{a\in G}\chi(a)
               \frac{\zeta_q^a+1}{\zeta_q^a-1}\in\mathbb Q(\zeta_m).
$$

Indeed the fraction is $\cot(\pi a/q)/i$ and the terms at positive and negative integers contribute equally. The symmetric series agrees with twice the convergent positive sum. For a rational relation with coefficients $c_\chi$ write $F=\sum_\chi c_\chi\chi$. Apply the automorphism raising $\zeta_m$ to $s\in U$ to the relation among the $\alpha_\chi$, substitute $sa$ for $a$ and pair opposite units. Then

$$
 \sum_{n\in R}w_nF((n/s)^s)=0,\qquad
 R=\{1\le n<q/2:(n,q)=1\},\qquad
 w_n=\frac{\cot(\pi n/q)}{\cot(\pi/q)}.
$$

Here $w_1=1$ and $0<w_n\le1/n$ by monotonicity of $t\cot t$ on $(0,\pi/2)$. The odd characters form a complex basis of the odd functions by orthogonality. Independent rational relations remain independent over $\mathbb C$ as coefficient vectors, by a nonzero rational minor. Their images therefore give $N-d_-(q)$ independent odd solutions of the displayed system. Arbitrary complex coefficients need not be fixed by the automorphisms.

## A family of permutations

For $Q\ge3$ write $G_Q=(\mathbb Z/Q\mathbb Z)^\times$, $M=\varphi(Q)$ and $m=\operatorname{lcm}(Q,M)$. For $b\in G_Q$ choose a unit $u_b$ modulo $m$ as follows. At a prime $p\mid Q$ take the least positive representative of $b\bmod p^{v_p(Q)}$ and use that same integer modulo $p^{v_p(m)}$. At primes of $m$ outside $Q$ take the residue one. In particular $u_b$ is odd and reduces to $b$ modulo $Q$.

For every $w\in G_Q$ the map

$$
                    b\longmapsto (wb^{-1})^{u_b}
$$

permutes $G_Q$. Suppose two images agree. Prove equality of the inputs modulo successive prime powers $p^j$ dividing $Q$, in increasing numerical order. Each prime power $\ell^a\mid\varphi(p^j)$ divides $m$ and is smaller than $p^j$. If $\ell$ does not divide $Q$, both exponents are one there. Otherwise equality of the inputs is already known modulo $\ell^{\min(a,v_\ell(Q))}$. If a higher lift is needed, the chosen representatives agree as integers. Thus the exponents agree modulo the group order $\varphi(p^j)$ and act invertibly. Cancelling the power and $w$ gives equality modulo $p^j$. Induction gives injectivity and hence bijectivity.

There is also a local form of this proof. For any prime $p\mid Q$, all components of the output at primes at most $p$ depend only on the corresponding input components. The inverse has the same property by the same induction. This is a statement about the specified lifts.

## A fixed prime and a deterministic choice

Suppose $k=v_p(q)$ tends to infinity for a fixed prime $p$. In the permutation construction take $Q=q$ and relabel the rows by $x=b^{-u_b}$. For positive integers $n$ coprime to $q$ put

$$
 T_n(x)=x n^{u_b},\qquad (P_nF)(x)=F(T_n(x)),\qquad A=\sum_{n\in R}w_nP_n.
$$

Each $P_n$ is a permutation matrix and $P_1=I$. The equations with $s=u_b$ give $N-d_-(q)\le\dim_{\mathbb C}\ker A$, where the kernel is in the entire space $\mathbb C^G$. No invariance of odd functions under each permutation is required. Matrices for distinct $n\in R$ are orthogonal under $M^{-1}\operatorname{tr}(UV^*)$ because their destinations differ in every row.

For two distinct fixed words $v,w$ in integers greater than one, write $T_v,T_w$ for the maps obtained by applying the letters in reading order. The empty word is allowed. We show, along moduli coprime to the letters, that

$$
       \Pr_{x\in G}\{T_v(x)=T_w(x)\}\longrightarrow0
$$

for uniform $x$. Words can have equal ordinary products.

## Local coordinates

Let $h=1$ at an odd prime and $h=2$ at two. Take $k>h$, $B=p^h\mathbb Z_p$ and let $\Omega$ consist of the $(p-1)$st roots of unity in $\mathbb Q_p$ at odd $p$, or $\{1,-1\}$ at two. A unit has a unique expression $\tau\exp z$ with $\tau\in\Omega$ and $z\in B$. At odd $p$ the torsion coordinate lifts the residue by Hensel's lemma. At two it records the sign modulo four. The logarithm and exponential give inverse isometries between $1+B$ and $B$. See [Conrad on power series over local fields](https://kconrad.math.uconn.edu/blurbs/gradnumthy/infseriespadic.pdf#page=33). In particular one can reduce $z$ modulo $p^k$. Write a letter $n=\omega_n\exp c_n$. These $c_n$ are nonzero and distinct for distinct letters, since the only positive rational root of unity is one.

Start with uniform $b$ and condition on the components at primes less than $p$ and on $\tau$ at $p$. The coordinate $z$ is uniform modulo $p^k$ in $B$. At a step let $b'$ be the inverse row label at $T_n(x)$, so

$$
              (b')^{-u_{b'}}=(n/b)^{u_b}\pmod q .
$$

All components below $p$ remain independent of the initial $z$ by the local permutation property. For odd $p$ the exponents modulo $p-1$ are determined by these smaller primes. At two they are odd. Thus $(\tau')^{-u_{b'}}=(\omega_n/\tau)^{u_b}$ determines $\tau'$ independently of $z$. Taking logarithms on the principal units and using $u_b\equiv b\bmod p^k$ gives

$$
                z'e^{z'}=a e^z(z-c_n)\pmod {p^k},\qquad
                a=\tau/\tau'\in\Omega.
$$

For fixed words, only finitely many edge constants are possible even when the remaining prime factors of $q$ vary.

The map $t\mapsto te^t$ on $B$ is an isometry. In $(t-s)e^t+s(e^t-e^s)$ the second term is strictly smaller in norm than the first for $t\ne s$. The inverse at $y\in B$ is obtained by iterating $t\mapsto ye^{-t}$ from zero. This gives a strict contraction. The same iteration works in the complete ring $\mathbb Q_p\langle X\rangle$ of restricted power series, with coefficients tending to zero and the maximum coefficient norm, for $\|y\|\le p^{-h}$. Indeed the exponential is convergent and has Lipschitz constant at most one on this ball, by $v_p(j!)\le(j-1)/(p-1)$. Hence starting with $z=p^hX$ we can lift all steps to analytic identities on the closed unit disc and reduce the resulting values compatibly modulo $p^k$.

## Distinguishing the analytic functions

Form the tree of prefixes of the two words, identifying a common prefix once. Put $z_\varnothing=p^hX$ and for each edge $u\to un$ take any $a_{un}\in\Omega$ and define

$$
         z_{un}e^{z_{un}}=a_{un} e^{z_u}(z_u-c_n).
$$

All node variables together with $E=e^{z_\varnothing}$ are algebraically independent over $C=\mathbb Q_p$. We give the proof since a distinction of the ordinary products of the letters would be insufficient.

In $C((X))$ use differentiation with respect to $X$, whose constant field is $C$. Each analytic exponential $E_i=e^{z_i}$ satisfies $E_i'/E_i=z_i'$. By [Ax's differential theorem, formulation (SD) in Kuhlmann, Matusinski and Shkop](https://arxiv.org/pdf/1204.0498#page=1), if $s$ node variables are rationally linearly independent modulo constants, these variables and their exponentials have transcendence degree at least $s+1$ over $C$. The theorem applies to the root since its derivative is nonzero.

Proceed with parents before children. For the existing nodes write

$$
 E_i=ER_i,\qquad R_\varnothing=1,\qquad
 R_{un}=a_{un}R_u(z_u-c_n)/z_{un}.
$$

Assume the existing variables and $E$ are algebraically independent. A new $y=z_{un}$ is nonzero because its parent is nonconstant. Any rational linear dependence modulo constants would give $y=c+\sum_i r_i z_i$, $c\in C$, $r_i\in\mathbb Q$. Clear denominators with $d>0$. The logarithmic derivative of $E_{un}^d/\prod_i E_i^{dr_i}$ vanishes. Thus for some $c_1\in C^\times$,

$$
 E^{d(1-\sum_i r_i)}
     \left(a_{un}R_u\frac{z_u-c_n}{y}\right)^d
            =c_1\prod_i R_i^{dr_i}.
$$

Since $y$ is assumed affine in the old variables, independence of $E$ implies $\sum r_i=1$. The irreducible factor $z_u-c_n$ in the polynomial ring on these variables has order zero in all old $R_i$. Denominators are node variables, $c_n\ne0$, and other edges out of $u$ have different letters. Comparing its orders forces $y$ to be a scalar multiple of $z_u-c_n$. The sum of coefficients forces that scalar to be one. Substitution now requires $e^{-c_n}=a_{un}$, impossible since $\omega_n/n$ is not a root of unity.

Thus the enlarged list of node variables is rationally independent modulo constants. The field of those $s$ variables and their exponentials is generated by the variables and $E$ by the recursion. Ax's lower bound of $s+1$ proves the induction. This argument uses the differential theorem alone.

## From analytic separation to collision probabilities

The difference $z_v-z_w$ is a nonzero restricted power series. By [Strassmann's theorem, Conrad, Theorem 10.1](https://kconrad.math.uconn.edu/blurbs/gradnumthy/infseriespadic.pdf#page=37), it has only finitely many zeros in $\mathbb Z_p$. The Haar probabilities of divisibility by $p^k$ decrease to zero. In fact for each fixed pair of words the decay is $O(p^{-\delta k})$ for some $\delta>0$ depending on the words and $p$. Near a zero of multiplicity $d$ the absolute value is a positive constant times the $d$th power of the distance to that zero, by expansion there. Off disjoint small balls around the zeros it has a positive minimum by compactness. The measure near a zero is therefore $O(p^{-k/d})$, and a zero-free difference has no such events for large $k$.

Each congruence depends only on $X\bmod p^{k-h}$ by the isometries, so the probability agrees with the finite count. Equal destinations imply equal inverse row labels, hence the congruence is necessary. There are only finitely many choices of the edge constants. Taking their maximum and averaging over the conditioned components proves the required estimate. The exponent obtained here need not be uniform in the word lengths or in $p$.

## From collisions to a dimension estimate

For matrices on $\mathbb C^G$ put $\|V\|_2^2=M^{-1}\operatorname{tr}(VV^*)$, distinct from the operator norm. Fix $r\ge2$ and an integer $j\ge1$. Put $S=R\cap[2,r]$ and split

$$
 A=I+B_r+C_r,\qquad B_r=\sum_{n\in S}w_nP_n,\qquad
 \|C_r\|_2\le r^{-1/2},\qquad \|B_r\|_{\rm op}\le\log r .
$$

Indeed the tail uses orthogonality and $\sum_{n>r}n^{-2}\le1/r$ for integer $r$, while each permutation has operator norm one. Expand $B_r^j$ over words in $S^j$. The normalized matrix inner product of two permutation terms without their weights is the proportion of agreeing rows. By the collision estimate the total contribution of distinct words tends to zero. The alphabet can vary since there are just finitely many possible subsets of $\{2,\ldots,r\}$. The diagonal contribution is $(\sum_{n\in S} w_n^2)^j$. Consequently

$$
                 \limsup\|B_r^j\|_2\le(\zeta(2)-1)^{j/2}.
$$

Let $\Pi$ be the orthogonal projection onto the full kernel of $A$. Iterating $\Pi=-B_r\Pi-C_r\Pi$ and using $\|\Pi\|_{\rm op}\le1$ gives

$$
 \sqrt{\dim\ker A/M}=\|\Pi\|_2
       \le\|B_r^j\|_2+r^{-1/2}\sum_{i=0}^{j-1}(\log r)^i .
$$

First take the upper limit along the moduli. Then send the integer $r$ to infinity with $j$ fixed, and finally send $j$ to infinity. Since $\zeta(2)-1<1$, we obtain $\dim\ker A=o(M)$, hence $N-d_-(q)=o(N)$. The parity decomposition gives the result for all nonprincipal characters.

## Sequences with bounded valuations at every fixed prime

It remains to consider sequences $q\to\infty$ with $\sup_q v_p(q)<\infty$ for each fixed $p$. Bounds may depend on $p$. We now use the entire set of conjugates over each leading coordinate.

## Fibers of the leading coordinate

For $x\in G$ draw $s$ uniformly among the units in $U$ with $s^{-s}=x\bmod q$. To justify this choice, process the primes $p\mid m$ in increasing order, writing $e=v_p(q)$, $f=v_p(m)$. If $e=0$, choose a uniform unit modulo $p^f$. Otherwise determine $s$ modulo $p^j$ for $j=1,\ldots,e$ in turn. Its exponent modulo $\varphi(p^j)=(p-1)p^{j-1}$ is already known from smaller primes and the previous digit. Since this exponent is a unit modulo the group order, the power is invertible and determines the base uniquely. At group order one the base is automatic. Uniqueness ensures compatibility. Choose the remaining lift to $p^f$ uniformly.

The number of choices at each free step is independent of $x$ and of earlier choices. Thus every fiber is nonempty, all fibers have the same size, and this sampling is uniform. The same counts hold for $s\mapsto(n/s)^s$ for every unit $n$, since knowing $n/s$ determines $s$.

Define new operators by

$$
     (P_nF)(x)=\mathbb E_{s\mid x} F(xn^s),\qquad
     A=\sum_{n\in R}w_nP_n.
$$

Here $P_1=I$ and $N-d_-(q)\le\dim\ker A$ by averaging the cotangent equations. Uniform $x$ yields uniform $s$ and then uniform $xn^s$ by the fiber counts. Thus the matrices are doubly stochastic and their operator norms are at most one by Jensen's inequality. For the normalized matrix norm above one has, for every $J\subset R$,

$$
             \left\|\sum_{n\in J}w_nP_n\right\|_2^2
                      \le\sum_{n\in J}w_n^2.
$$

Indeed use the same draw of $s$ for the entire row. The destinations are distinct before averaging because $\gcd(s,M)=1$. Apply Jensen's inequality to the random row. This proves the same one-step tail bound as for the permutations.

## An elementary estimate for sparse sums

For a positive integer $k$, a prime $t$ and uniform $X$ in $\mathbb F_t^\times$, take $f(X)=\sum_{i=1}^k a_i X^{e_i}$ with all coefficients nonzero. Suppose every difference of two distinct indexed exponents has additive order at least $L$ modulo $t-1$. Then the proportion of roots is bounded by a function of $k,L$ tending to zero for fixed $k$ as $L\to\infty$.

Indeed let $b_1=0$ and $b_k=\min(1,\sqrt{L^{-1}+b_{k-1}})$. For an independent uniform $Y$ the pair $X,YX$ is independent and uniform. If both are roots then $f(YX)-Y^{e_k}f(X)=0$. Condition on $Y$. The difference vanishes as a formal sum with probability at most $1/L$, since then $Y^{e_1-e_k}=1$. Otherwise at most $k-1$ terms remain and the same separation holds. Induction gives the bound $b_k$ since this sequence is nondecreasing in $k$.

## Coupling paths in a tree

Fix a finite rooted tree with edges labelled by integers greater than one, distinct among siblings, and take moduli coprime to the labels. Give the root a uniform $x_\varnothing\in G$. At each node $v$ sample $s_v$ from its fiber with fresh independent free choices, including at leaves. For an outgoing edge with label $n$, set

$$
                   x_{vn}=x_v n^{s_v}\bmod q.
$$

All children of one node share its exponent. Generate the data prime by prime, and within a prime from root to leaves. This order is valid since the exponent at $p^e\mid q$ reads only primes at most $p$. At a prime $t\mid q$, after conditioning on all smaller components, $X=x_\varnothing\bmod t$ remains uniform on the nonzero residues. The identities

$$
       x_v=A_vX,\qquad s_v=B_vX^{e_v}\pmod t,\qquad
       e_v=-s_v^{-1}\bmod(t-1),\qquad B_v=A_v^{e_v}
$$

hold for $t>2$. The multipliers $A_v$ are products of the powered labels. These multipliers and all exponents modulo $t-1$ are already fixed by the smaller primes. The expression for $s_v$ follows from $s_v^{-s_v}=x_v$. At $t\mid m$ outside $q$ the residues $s_v\bmod t$ are independent uniform units.

We prove the following two assertions for distinct nodes $v,w$ by induction on their maximum depth.

- For primes $t\mid q$ tending to infinity and a fixed positive integer $K$, the probability of $(x_v/x_w)^K=1\bmod t$ tends to zero.
- For divisors $D\mid m$ tending to infinity, the probability of $s_v=s_w\bmod D$ tends to zero.

Depth zero is vacuous. Use the second assertion at smaller depth to prove the first at the current depth, then prove the second at the current depth.

## From exponent separation to separation of node values

After cancelling the common path,

$$
                         x_v/x_w=\prod_{a\in I}r_a^{s_a}\pmod t
$$

where $I$ is a nonempty set of distinct departure nodes of strictly smaller depth. The $r_a$ are fixed positive rationals different from one. At a fork use the ratio of the distinct outgoing labels, and elsewhere a label or its inverse. If one node is an ancestor of the other only the remaining path occurs.

Let $H$ be the order of the subgroup generated by the $r_a^K$ in $\mathbb F_t^\times$. Then $H\mid t-1$ and $H\to\infty$. Otherwise some bounded positive power of a fixed positive rational different from one would be one modulo infinitely many primes. In a cyclic quotient of order $D\mid H$ the collision requires $\sum_{a\in I}h_as_a=0\bmod D$, where the images $h_a$ generate the quotient. We may use either of two types of divisors on a subsequence. Every sequence tending to infinity has a subsequence with a growing prime divisor or with growing powers of a fixed prime. Applying this observation to any putative sequence of probabilities bounded away from zero suffices.

First take $D=p^j$ with $p$ fixed and $j\to\infty$. Some $h_a$ is a unit modulo $p$. Condition on the components at smaller primes and, when $e=v_p(q)>0$, on the data modulo $p^e$. All higher lifts at different nodes are independent uniform choices since the descendants modulo $p^e$ do not read those lifts. Thus the probability is at most $p^{e-j}$ for $j>e$. For $e=0$ use $1/\varphi(p^j)$ instead. Both bounds vanish by the bounded valuation hypothesis.

Now take $D=\ell$ prime with $\ell\to\infty$. If $\ell\nmid q$, a nonzero coefficient gives a bound of $1/(\ell-1)$. If $\ell\mid q$, use the monomial representation at $\ell$ to obtain a sparse sum in the uniform root coordinate. For distinct $a,b\in I$, an additive order of $e_a-e_b$ at most $L$ implies $(\ell-1)\mid L!(s_a-s_b)$ by invertibility of the exponents. Hence the two exponents $s_a,s_b$ agree modulo

$$
                   (\ell-1)/\gcd(\ell-1,L!).
$$

For fixed $L$ this divisor of $m$ tends to infinity. The induction hypothesis at smaller depth shows that the union of these exceptional events has probability tending to zero. These events depend only on primes smaller than $\ell$. Conditional on the remaining good choices, discard zero coefficients and use the sparse sum estimate. First take the upper limit along the sequence and then send $L$ to infinity. This proves the first assertion.

## Separation of the current exponents

For $D\mid m$ tending to infinity use the same choice of prime powers or growing primes. Powers of a fixed prime and primes outside $q$ are handled by the independent free choices. For a growing prime $t\mid D$ that divides $q$, condition on the components below $t$. Let $b$ be the additive order of $e_v-e_w$ modulo $t-1$. If $b>L$, equality of the exponents modulo $t$ requires $X^{e_v-e_w}=B_w/B_v$, with conditional probability at most $1/L$. Otherwise $(t-1)\mid L!(s_v-s_w)$. Equality modulo $t$ would then imply

$$
                  (x_v/x_w)^{L!}=1\pmod t
$$

by $x_i=s_i^{-s_i}$. The first assertion at this depth bounds the unconditional probability of the latter event by $o(1)$ for each fixed $L$. Taking the upper limit and then letting $L$ grow proves the second assertion. This completes the induction.

The largest prime factor of $q$ tends to infinity under the bounded valuation assumption. With this prime and $K=1$, distinct nodes have equal destinations in $G$ with probability $o(1)$.

## Averaged powers and the two alternatives

Use the same $S,B_r,C_r$ as in the fixed prime calculation, with the new matrices. The one-step bounds have already been proved. For fixed $r,j$ take all words in $S$ down to depth $j$ and give each terminal node $v$ the product $W_v$ of the weights along its path. Conditional on the starting point, the row of $B_r^j$ is the expectation of $\sum_{v\in S^j}W_v\mathbf e_{x_v}^{\mathsf T}$, since each individual path has the required transition law. Shared randomness between paths is allowed. Jensen's inequality gives

$$
 \|B_r^j\|_2^2\le\sum_{v,w\in S^j}W_v W_w\Pr(x_v=x_w)
       \le(\zeta(2)-1)^j+o(1).
$$

Here finitely many choices of alphabet suffice, including the empty one. The projection estimate and the same order of limits give $N-d_-(q)=o(N)$ along every sequence with bounded valuations at fixed primes.

If the unrestricted result failed, there would be a sequence of moduli tending to infinity with relative odd defect bounded below by a positive constant. Either some fixed prime has unbounded valuation along it, allowing extraction of a subsequence covered by the analytic argument, or the entire sequence is covered by the prime descent. Both alternatives give a contradiction. The even contribution now gives the second limit.

## Reproduction and limits

From the code directory run

```
node 161D-audit.cjs
```

The program tests equal fiber sizes and column sums through modulus 140 for the first six available labels or all labels if fewer are available. It counts 117380 choices of the conjugating unit. It also checks parameters in the included table of 8190 moduli from [companion note PC-ESP-01-A324](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A324/paper.md). This table is incidental to the limit. The script checks consistency of the recorded ranks without reconstructing their pivots.

## Additional arguments and certificates

### [A325](../../articles/PC-ESP-01-A325/paper.md)

The result permits a nonzero space of rational relations of sublinear dimension. In particular the argument for powers of two uses principal units modulo four and does not give exact rank for every such power.

## Attribution within the study

**A325 and A326.** The fixed-prime exponential collision estimate enters the induction over all moduli. The limiting dimension formula is compatible with a nonzero space of relations.
