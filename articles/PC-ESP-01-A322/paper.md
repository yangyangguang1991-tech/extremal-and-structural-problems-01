# Dirichlet L-values of matching parity at overlapping moduli

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A322

**Theorem.** Let $k\ge2$ be an integer. Take Dirichlet characters $\chi_j$ modulo $q_j$ of parity $\chi_j(-1)=(-1)^k$. Inflate them to characters $\psi_j$ of the units modulo a common multiple $Q\ge3$. If these group characters are pairwise distinct, the values $L(k,\chi_j)$ are linearly independent over $\mathbb Q$. The Dirichlet series use the original moduli, including their original Euler factors. Modulus one gives $\zeta(k)$ at even $k$.

For a more precise coefficient field, put $L=\operatorname{lcm}_j\operatorname{ord}(\psi_j)$, $e=\operatorname{lcm}(Q,L)$, and let $e_0$ be the largest divisor of $e$ coprime to $Q$. Write $\zeta_t=\exp(2\pi i/t)$. The conclusion holds over any number field $K\subset\mathbb C$ satisfying

$$
                  K\cap\mathbb Q(\zeta_e)\subseteq\mathbb Q(\zeta_{e_0}).
$$

The use of the actual character orders can reduce the field in the intersection test. Repetitions after inflation cannot simply be allowed. For example all principal characters at even $k$ give rational multiples of the same zeta value.

## Relation to previous results

[Gun, Kandhil and Philippon, Theorems 1 to 4](https://arxiv.org/pdf/2212.00366#page=2) discuss Okada's result and prove joint statements for pairwise coprime moduli under a field intersection hypothesis. Their coefficient field can contain all the character values. See also the [journal article](https://doi.org/10.1016/j.jnt.2022.09.016). The result here allows overlapping moduli over the rationals, with a different restriction for larger coefficient fields. In particular, one can use all the matching characters at a single modulus, or any finite set of distinct primitive characters of matching parity. [Mistiaen](https://arxiv.org/pdf/2512.02612#page=1) studies variation of the argument for a fixed character with the opposite parity. Baker's question at one is discussed by [Kandhil and Rath](https://arxiv.org/pdf/2212.00358#page=6).

## A family of permutations

For $Q\ge3$ write $G_Q=(\mathbb Z/Q\mathbb Z)^\times$, $M=\varphi(Q)$ and $m=\operatorname{lcm}(Q,M)$. For $b\in G_Q$ choose a unit $u_b$ modulo $m$ as follows. At a prime $p\mid Q$ take the least positive representative of $b\bmod p^{v_p(Q)}$ and use that same integer modulo $p^{v_p(m)}$. At primes of $m$ outside $Q$ take the residue one. In particular $u_b$ is odd and reduces to $b$ modulo $Q$.

For every $w\in G_Q$ the map

$$
                    b\longmapsto (wb^{-1})^{u_b}
$$

permutes $G_Q$. Suppose two images agree. Prove equality of the inputs modulo successive prime powers $p^j$ dividing $Q$, in increasing numerical order. Each prime power $\ell^a\mid\varphi(p^j)$ divides $m$ and is smaller than $p^j$. If $\ell$ does not divide $Q$, both exponents are one there. Otherwise equality of the inputs is already known modulo $\ell^{\min(a,v_\ell(Q))}$. If a higher lift is needed, the chosen representatives agree as integers. Thus the exponents agree modulo the group order $\varphi(p^j)$ and act invertibly. Cancelling the power and $w$ gives equality modulo $p^j$. Induction gives injectivity and hence bijectivity.

There is also a local form of this proof. For any prime $p\mid Q$, all components of the output at primes at most $p$ depend only on the corresponding input components. The inverse has the same property by the same induction. This is a statement about the specified lifts.

## Conjugation after normalization

For $q>1$ and a unit $a$ modulo $q$, put

$$
 T_{q,k}(a)=(2\pi i)^{-k}\sum_{n\equiv a\bmod q,\ n\in\mathbb Z} n^{-k}.
$$

At $k=1$ take symmetric limits. The partial fractions of the cotangent and differentiation in the real variable $a$ give

$$
 T_{q,k}(a)=R_{q,k}(\zeta_q^a),\qquad
 R_{q,1}(z)=\frac{z+1}{2q(z-1)},\qquad
 R_{q,k+1}(z)=-\frac{z}{kq}R_{q,k}'(z).
$$

For differentiation interpret the summands as $(a+qv)^{-k}$, $v\in\mathbb Z$. The differentiated series converges locally uniformly away from the poles. By parity,

$$
 \alpha_j=\frac{L(k,\chi_j)}{(2\pi i)^k}
 =\frac12\sum_{a\in G_{q_j}}\chi_j(a)T_{q_j,k}(a)
 \in D=\mathbb Q(\zeta_e).
$$

At modulus two take the trivial unit group. For modulus one use the principal character modulo two and divide its value by $1-2^{-k}$, giving a rational normalized value. Since $e\mid m$, the automorphism $\sigma_b$ raising $\zeta_e$ to $u_b$ exists and fixes $\mathbb Q(\zeta_{e_0})$. Reindexing the finite sum by $a\mapsto ba$ gives

$$
           (2\pi i)^k\sigma_b(\alpha_j)=
           \chi_j(b)^{-u_b} L(k,\chi_j^{u_b}).
$$

The power preserves parity. No automorphism is applied term by term to an infinite series. The restriction of $\operatorname{Gal}(KD/K)$ to $D$ is $\operatorname{Gal}(D/(K\cap D))$ since $D$ is Galois and its elements fixed by the restriction group are precisely $K\cap D$. Thus each $\sigma_b$ extends fixing $K$. A relation over $K$ would annihilate every row in this display.

## A uniform lower bound

Equip functions on $G_Q$ with the probability $L^2$ norm. For arbitrary complex numbers $c_j$ define

$$
 V_n(b)=\sum_{j:\ (n,q_j)=1}c_j\chi_j(nb^{-1})^{u_b}.
$$

Choose $w_n$ to be $n$ at each full prime power dividing $Q$ whose prime does not divide $n$, and one at the others. It agrees with $n$ modulo every retained $q_j$. Thus $V_n$ is a row permutation of $\sum_{j:(n,q_j)=1}c_j\psi_j$, by the permutation just proved. Orthogonality gives

$$
 \|V_n\|_2^2=\sum_{j:(n,q_j)=1}|c_j|^2\le\|c\|_2^2=\|V_1\|_2^2 .
$$

Here the coefficient norm is Euclidean. The sum $\sum_{n\ge1}n^{-k}V_n$ is the combination of the conjugate columns above. Its norm lies between $(2-\zeta(k))\|c\|_2$ and $\zeta(k)\|c\|_2$ by the triangle inequality. The lower factor is positive since $\sum_{n\ge2} n^{-2}<\int_1^\infty t^{-2}\,dt$. The only possible relation is zero.

## Different integer arguments

Use one family at each of finitely many distinct integer arguments. At each argument the full family must satisfy the hypotheses jointly, with its own common multiple. One may also adjoin the number one. Indeed a relation becomes a polynomial in $2\pi i$ with algebraic coefficients, with one coefficient for each argument. Transcendence of $\pi$ forces each coefficient to vanish. This reasoning also allows any independently established $K$-independent set of odd values at one since their normalized values are algebraic by the same symmetric formula. For $K=\mathbb Q$, see the finite range in [companion note PC-ESP-01-A324](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A324/paper.md). The norm estimate itself fails at one because the absolute tail diverges.

## Reproduction

In the code directory run

```
node 161-verify.cjs
```

The program checks permutations for moduli from 3 to 220 and the finite conjugation identities at selected common multiples for arguments one through six. It tests compatibility of the unit lifts when some Euler factors vanish. The unrestricted result and the coefficient field assertion use the proof above.
