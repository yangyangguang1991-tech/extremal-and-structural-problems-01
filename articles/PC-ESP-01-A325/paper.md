# Baker's dimension problem at high powers of a fixed prime

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A325

**Theorem.** Fix a prime $p$. As $v_p(q)\to\infty$, with no restriction on the other prime factors,

$$
        \frac{d_-(q)}{\varphi(q)/2}\longrightarrow1,\qquad
        \frac{d(q)}{\varphi(q)-1}\longrightarrow1.
$$

We prove exponential decay of collision probabilities for any fixed pair of distinct words in certain permutations. The subsequent operator estimate gives no uniform exponential rate for the dimension. The more general limit in [companion note PC-ESP-01-A326](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A326/paper.md) also requires an argument for large prime divisors.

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

The result permits a nonzero space of rational relations of sublinear dimension. In particular the argument for powers of two uses principal units modulo four and does not give exact rank for every such power.
