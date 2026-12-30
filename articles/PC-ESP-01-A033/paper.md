# Multiplicative subgroups and quadratic extensions in the construction of balanced triangles

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A033

For odd moduli we give a sufficient criterion using multiplicative subgroups in prime fields or quadratic extensions. It produces both side lengths $L$ and $L-1$ for a common multiple $L$ satisfying the conditions below. A separate construction permits a sign change in one power condition.

A Steinhaus triangle of side $n\ge1$ over $\mathbb Z/m\mathbb Z$ has a top row of $n$ entries. Taking adjacent sums gives each subsequent row, shortening by one each time. Balance means that all $m$ residues occur equally often, so $2m\mid n(n+1)$ is necessary. We call such a side admissible. For the distinction between infinitely many sides and every admissible side see [Chappelon](https://arxiv.org/html/2508.05159v1#S1). All coordinates below start at zero.

## A subgroup criterion

Let $m$ be odd, $m\mid L$ and $n=L$ or $L-1$ positive. For each prime $p\mid m$ choose an element $a$ in $\mathbb F_p$ or $\mathbb F_{p^2}$, put $b=1+a$ and suppose
$$
a^L=b^L=1,\qquad \ell(H)\ne0\quad(H\in\langle a,b\rangle)
$$
for a linear functional $\ell$ to $\mathbb F_p$. The choices are independent for different primes. In the prime field use the identity functional.

For $p^e\parallel m$, lift the field elements to the ring modulo $p^e$. In degree two lift the defining monic irreducible polynomial to a monic integer polynomial and use the quotient by it over $\mathbb Z/p^e\mathbb Z$. Use $A$ lifting $a$, $B=1+A$, and lift the functional on the chosen basis to $\widetilde\ell$. The reductions of $A,B$ are nonzero in the field, so they are units in the lifted ring, by lifting their inverses and summing a finite geometric series. For any integer $c$ take
$$
x_j=(j+c)\widetilde\ell(A^j),\qquad
(D^ix)_j=\widetilde\ell\big(A^j B^i(j+c+iA/B)\big)
$$
in this component. Here $D$ takes adjacent sums and the second formula follows by induction using $1+A=B$. Combine the top rows componentwise by the Chinese remainder theorem.

### Proof by removing one prime factor

Induct on $m$, with modulus one immediate. Let $p$ be the largest prime factor, $e$ its multiplicity and $M=m/p$. Put
$$
t=p^{v_p(L)-e+1},\qquad h=L/t.
$$
Then $p\mid t$, $M\mid h$ and $p\nmid h/M$. In any component $q^s\parallel m$ the orders of the field elements divide both $L$ and $q^2-1$. All prime factors of $(q-1)(q+1)$ are strictly below $p$ since $q$ is odd and $q\le p$. Hence the orders divide $h$. Also $q^{s-1}\mid h$ and the orders are prime to $q$. If $A^d=1+qZ$ for the field order $d$, successive $q$th powers increase the congruence precision by at least one by the binomial theorem. Since $d q^{s-1}\mid h$, both $A^h$ and $B^h$ are one modulo $q^s$.

Fix $i=i_0+hu$, $j=j_0+hv$ with $0\le i_0,j_0<h$. The block has $u,v\ge0$ and $u+v<D_0$, where $D_0=t$ or $t-1$ since $i_0+j_0+(L-n)\le2h-1$. By the entry formula the color modulo $M$ is constant. Subtract the initial color in the block, divide by $M$ and reduce modulo $p$. The result is
$$
(h/M)\big(\ell(Ha/b)u+\ell(H)v\big),\qquad H=a^{j_0}b^{i_0}.
$$
Division here means division by $p^{e-1}$ in the component modulo $p^e$ followed by multiplication by the inverse of $M/p^{e-1}$ modulo $p$. The two slopes and their difference are nonzero by the condition on $Ha/b,H,H/b$.

For a nontrivial additive character let $\alpha,\beta$ be its two slope values. They are distinct $p$th roots different from one, and
$$
\sum_{\substack{u,v\ge0\\u+v<D_0}}\alpha^u\beta^v
=\sum_{r=1}^{D_0}\frac{\alpha^r-\beta^r}{\alpha-\beta}=0.
$$
Each complete period sums to zero and its last summand is zero. Fourier inversion shows that each block is uniform over the $p$ lifts of its color. Reduction of the original rule modulo $M$ uses the same data at smaller exponents and is balanced by induction. This proves balance modulo $m$.

## A recurrence with no field search

Suppose every prime $p\mid m$ is congruent to 13 or 37 modulo 60. Take $L$ divisible by $m$ and by every $2(p+1)$. The rule uses an integer recurrence.
$$
x_j=jC_j,\qquad C_0=2,\quad C_1=-3,\quad C_{j+2}=-3C_{j+1}-C_j .
$$
Indeed $p\equiv1\pmod4$ and $p\equiv\pm2\pmod5$. Quadratic reciprocity makes five a nonsquare. The roots of $a^2+3a+1=0$ are conjugate inverses, so $a^p=a^{-1}$. Then $b^2=-a$ and $b^{p+1}=(1+a)(1+a^{-1})=-1$. As $(p+1)/2$ is odd, $a^{(p+1)/2}=1$. Also $b^{p-1}=a^{-1}$. Thus $H^{p-1}$ has odd order for every element in the generated subgroup. It cannot equal $-1$, giving $H+H^p\ne0$. Use this trace functional. The involution on the lifted quadratic ring sending $A$ to $A^{-1}$ gives $C_j=A^j+A^{-j}$ and hence the stated recurrence. For example $m=37$, $L=2812$ gives 106,818 copies of each residue at side 2811.

## Adjacent fourth powers

For $p\equiv5\pmod{24}$ and $p\ge29$ we can choose $a$ and $a+1$ to be nonzero fourth powers. At 29 and 53 take 23 and 15 respectively. At larger primes use a character of order four and sum its four powers, including the principal character, extending all four by zero at zero. The sum is four times the indicator of the nonzero fourth powers.

If $N_4$ counts adjacent pairs, expansion of $16N_4$ yields the principal contribution $p-2$, six terms with one principal character and three nonprincipal pairs with principal product, each of modulus one, and six remaining terms of modulus $\sqrt p$. These are the [Jacobi sum evaluations in Conrad's notes](https://kconrad.math.uconn.edu/blurbs/gradnumthy/Gauss-Jacobi-sums.pdf#page=4) after a change of sign in the variable. Thus $16N_4\ge p-11-6\sqrt p>0$ for the remaining primes in this progression. For $m=p^s$, any multiple of $p^s(p-1)/4$ suffices for $L$.

## A reflected construction

Now let $m=p^e$ for an odd prime $p$, with $p^e\mid L$. Suppose $a$ in the prime field has odd order, $a^L=1$ and $b^L=-1$ for $b=1+a$. Use an integer lift $A$ and the top row
$$
x_j=A^j(j+c)-A^{n-1-j}(n-1-j+c).
$$
The preceding lifting argument gives $A^h=1$ and $(1+A)^h=-1$ modulo $p^e$, as follows. $b^h$ in the field must be $-1$ since raising to $t$ is bijective there. Thus $b^{h/p^{e-1}}=-1$ in the field as well, and lifting this congruence by $p^{e-1}$st powers gives the claim.

The reflected row at depth $i$ is the difference of the original formula at $j$ and at $n-1-i-j$, since adjacent sums commute with reversing a finite row. In a block divide out $(-1)^u$. What remains is affine in $u,v$. With $J=a^{j_0}$, $K=a^{n-1-i_0-j_0}$ and $\tau=a/b$, its slopes after removing the common nonzero factor are
$$
\tau J+(1-\tau)K,\qquad J+K.
$$
These and their difference cannot vanish. Multiplication by $b$ would require $aJ=-K$, $J=-K$ or $J=-aK$, all impossible for powers of an element of odd order. The preceding block test therefore applies after removal of the sign.

For clarity, the sign can vary inside a block. Count residues up to the equivalence $x\sim-x$. The sign leaves these classes unchanged. Above a nonzero class modulo $p^{e-1}$, the lifts of either representative meet each lifted class exactly once. Above zero the zero class has one representative and every other lifted class has two. Thus uniformity in the sign-corrected block distributes counts among lifted classes in proportion to their sizes. By induction the class counts modulo $p^{e-1}$ already have that property, starting at modulus one. In the actual triangle each row is antisymmetric, so the two members of each nonzero class occur equally often. This recovers full balance.

## Verification and context

Run **node code/triangle-19.cjs**. It counts the recurrence examples at moduli 13, 37, 169, 73 and 97, checks four prime-field examples and tests the reflected word at modulus 239 and side 4062. There $216^{17}=1$ and $217^{17}=-1$ modulo 239. It also checks the finite example at modulus 41 and side 1434 with $x_j=jC_{j\bmod7}$ and $C=(2,14,30,37,37,30,14)$.

See [Chappelon's odd-modulus work](https://arxiv.org/pdf/0908.2516#page=25) for other families, and [Lin's supplement](https://hexagonmath.org/pdf/2612.01894v1) for direct constructions and fixed moduli. The conditions here are sufficient and impose no converse on other constructions.
