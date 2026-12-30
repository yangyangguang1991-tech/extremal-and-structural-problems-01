# Power-law decay in binary cellular automata and a natural boundary for rule 164

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A208

A one-dimensional binary cellular automaton of radius at most nine asymptotically emulates the identity. From every nondegenerate Bernoulli law its density of ones decays as a positive constant times $n^{-1/2}$. For elementary rule 164 with $0<p<1$ the excess over equilibrium has order $p^n$, where $p$ is the initial density. Except at $p=1/2$ the excess has a generating function with a strong natural boundary, and every finite exponential fit incurs a positive explicit error at the scale $p^n$.

## Meaning of the conjecture

Write $c_n=\Pr_p((F^n X)_0=1)$ for independent input bits of mean $p$, and put $q=1-p$. Under the uniform word metric of [Fuks and Gomez Soto, equations (9) and (12)](https://arxiv.org/pdf/1306.1189#page=4), asymptotic emulation of the identity means
$$
 d(F^{n+1},F^n)=\Pr_{1/2}((F^{n+1}X)_0\ne(F^nX)_0)\longrightarrow0.
$$
The equality follows by taking a common input window. [Conjecture 1](https://arxiv.org/pdf/1306.1189#page=19) proposes a finite exponential asymptotic for $c_n$. We take the coefficients to be constant in $n$ as described in the text and interpret asymptotic equivalence as convergence of the ratio to one. The [journal abstract](https://doi.org/10.25088/ComplexSystems.23.1.1) also proposes exponential convergence.

The definitions allow general finite radii. The first result addresses that reading only. Rule 164 has $c_\infty>0$, so $c_n\sim c_\infty$ holds trivially. Our second result tests the finer question of the leading correction. An additive error tending to zero alone cannot distinguish the proposed convergence rates.

## A binary rule with algebraic decay

Call occurrences of $00011$ and $00101$ right and left markers respectively. Use the first bit as position. Delete every facing pair (right on the left, left on the right) at distance five or six. Move surviving markers one step in their directions and write their words on an otherwise blank string of zeros.

No proper nonempty suffix of either word is a prefix of either. Thus starts are at least five apart and deletions are disjoint. Facing neighbors that survive were at least seven apart. Nonneighbors were at least ten apart. All new words are disjoint and there are no spurious occurrences, since any such occurrence would have to overlap a written word. To produce a one at $j$, test right starts $j-4,j-5$ and left starts $j-1,j-3$. Each test reads five bits and checks opposite starts five or six steps ahead. All these sites lie in $[j-9,j+9]$.

Write $\rho=2p^2q^3$ for the intensity of starts. Given all positions, directions are independent fair signs. Indeed swapping either word at a specified start preserves probability, all positions and all other signs. This proves the finite conditional identities by integration over any event in the positions, then simultaneously for every finite set of sites by countability.

Pair a right marker with the first return to zero of the sum of signs read from it to the right, counting right as $+1$. With initial separation $D$, deletion takes place at step $\lceil(D-4)/2\rceil$. In fact deletions always remove adjacent matched signs. Every inner pair has separation at most $D-10$ and disappears earlier by induction. Neither end can be removed from outside. The distance falls by two until five or six is reached. Conversely every actual deletion traces back to a finite matched interval.

Given a start at zero let $M_n$ count starts in $[1,2n+4]$. The probability that a right marker survives $n$ steps conditional on positions is
$$
 s_{M_n},\qquad s_m=2^{-m}\binom m{\lfloor m/2\rfloor}.
$$
The next $m$ signs must have nonnegative partial sums. Reflection at the first negative step subtracts $\binom m{j+1}$ from $\binom mj$ for paths with $j\ge m/2$ positive steps, giving the stated sum. The left count has the same law. For either side the first four starts are excluded, and a choice of $k$ further starts has conditional probability $\rho^k$ if mutually separated by at least five, zero otherwise. Compressing each chosen word to a single site gives the exact generating polynomial
$$
 \mathbb E[t^{M_n}\mid 0\text{ is a start}]
 =\sum_{5k\le 2n+4}\binom{2n+4-4k}{k}\rho^k(t-1)^k.
$$
Indeed the available unconditioned bits on the right are indexed from 5 through $2n+8$. The left side uses the same number of fresh bits.

Translation invariance preserves the intensity of survivors under displacement. Every surviving word contributes two ones for $n\ge1$. Under the conditioning above, $\mathbb E M_n=2\rho n$ and $\operatorname{Var}M_n=O(n)$ since starts five apart or farther use disjoint windows. The probability of a deviation above $\epsilon n$ in absolute value is $O_\epsilon(1/n)$. On its complement apply Stirling's estimate $s_m\sim\sqrt{2/(\pi m)}$, then let $\epsilon$ decrease to zero. Thus
$$
 c_n=2\rho\,\mathbb E[s_{M_n}\mid 0\text{ is a start}]
 \sim 2\sqrt{\rho/(\pi n)}.
$$
At $p=1/2$ the disagreement probability is at most $c_n+c_{n+1}$, which tends to zero. No finite sum $\sum_i a_i\lambda_i^n$ with $|\lambda_i|\le1$ can have this asymptotic. After equal bases are merged, the unit-modulus terms would have to tend to zero. Their Cesaro mean square tends to the sum of squared moduli of the coefficients by the geometric sum formula. Thus only exponentially small terms remain. The same argument excludes eventual equality.

A reflection-symmetric variant uses $00[1011]00$ and $00[1101]00$, positions at the first bracketed bit. Bracketed cores contain no double zero and end in ones on both sides. They are uniquely delimited by double zeros, so starts are at least six apart and core swaps preserve all markers. Now delete at distances six or seven. The same spacing argument applies with each surviving core written on zeros. The right and left candidate starts lie respectively in $[j-4,j-1]$ and $[j-2,j+1]$, with detection window $[i-2,i+5]$ at start $i$. Radius eleven suffices. Here $\rho=2p^3q^5$, the horizon is $2n+5$, and reflection exchanges the directions. Dropping the first seven possible starts gives a count independent of the conditioning with variance $O(n)$ and mean $2\rho n+O(1)$. The same proof gives $c_n\sim3\sqrt{\rho/(\pi n)}$.

The particle and walk methods belong to the literature on [coalescent particles and gliders](https://arxiv.org/abs/1602.06093). See also the [three-state example of Fuks and Midgley-Volpato](https://arxiv.org/abs/1704.00716) for linear times exponential decay. The binary encoding here makes the observable the actual density of ones under the original product input.

## Elementary rule 164

The deterministic solution is credited to [Fuks, rule 164](https://lie.ac.brocku.ca/~hfuks/solvableca.html) and his [monograph](https://link.springer.com/book/10.1007/978-3-031-38700-5). We derive it to fix the parity conventions and make no priority claim for the density formula.

The update is $(a\land c)\lor(b\land\neg a\land\neg c)$ on consecutive bits $a,b,c$. A double zero persists. For an input $x$ let $U_i$ indicate all ones at $-i,-i+2,\ldots,i$. Set $P_0=x_0$ and for $i\ge1$ put
$$
 P_i=\left(1+\sum_{j=0}^i\binom ij x_{-i+2j}\right)\bmod 2.
$$
By induction $U_i=1$ forces a central one at time $i$, and a single zero at the left end of this row forces a zero. In the latter case the last update has unlike neighbors. The reflected assertion holds too. If $U_{i-1}=1$, the central bit at time $i-1$ is one, so the last update is $1+a+c$ modulo two. The neighboring subproblems have all-one inner rows. Induction and Pascal's identity give the central bit $P_i$ (the two added constants cancel when $i>1$).

If the left end is the sole zero of row $i$ and $U_{i-1}=0$, the central zero at time $i$ is permanent. Take the first inner zero at $-i+1+2t$. At time $t$ the sites $-i+t$ and $-i+t+1$ are zero by the left and right endpoint assertions respectively. The first lies on a path of forced zeros moving right one site per step by the same endpoint assertion. At each step the previous zero persists by the double zero, so permanence reaches the origin.

When $U_n=U_{n-1}=0$, take the least radius $s$ containing zeros on both parities. For $s=1$ the origin starts in a double zero. Otherwise $U_{s-2}=1$, $U_{s-1}=0$, and at least one of $x_{-s},x_s$ is zero. At time $s-1$ the central triple is $(x_{-s},P_{s-1},x_s)$. If the middle bit is zero it persists. If it is one and $x_{-s}=0$, row $s-1$ has a zero other than its right endpoint, since that endpoint alone would force a central zero. The permanence assertion at the left neighbor now applies. Likewise for a zero on the right. From time $s$ onward the center is therefore one exactly when the middle bit was one and both outside bits were zero.

These alternatives give, for $n\ge1$,
$$
 (F^nx)_0=U_n(1-U_{n-1})+U_{n-1}P_n+
 \sum_{i=1}^{n-1}(1-U_i)(1-x_{-i-1})(1-x_{i+1})U_{i-1}P_i .
$$
Only $i=s-1$ can contribute to the sum. Almost surely both parities eventually contain zeros in the expanding window, so bounded convergence proves asymptotic emulation.

## The exact rate and the obstruction to exponential fits

Let $s_2(i)$ count binary ones. Factoring $(1+z)^i$ modulo two into $1+z^{2^j}$ for each occupied position $j$ gives $2^{s_2(i)}$ odd binomial coefficients. With $i\ge1$ put
$$
 b_i=|1-2p|^{2^{s_2(i)}},\qquad E_i=\mathbb E P_i=(1+b_i)/2,\qquad
 a_i=p^i(E_i-p^{i+1}).
$$
The parity bias follows by multiplying expectations of $(-1)^{X_j}$. Since the parity rows are independent and $P_i=1$ when $U_i=1$, we obtain
$$
 c_n=p^{n+1}+a_n+q^2\sum_{i=1}^{n-1}a_i,\qquad
 c_\infty=q^2\sum_{i\ge1}a_i.
$$
The initial words $00100$ and $00$ can lock the center to one and zero respectively, so $0<c_\infty<1$. Subtraction and geometric summation give
$$
 R_n=\frac{c_n-c_\infty}{p^n}
 =p+(1-q^2)E_n-q^2\sum_{j\ge1}p^j E_{n+j}-\frac{2p^{n+2}}{1+p}.
$$
Since $1/2\le E_i\le1$, this lies between $p+p^2/2-2p^{n+2}/(1+p)$ and $p+1$. For $p=1/2$ one gets $c_n=1/12+(3/4)2^{-n}-(1/3)4^{-n}$. Both degenerate inputs $p=0,1$ are fixed.

Assume henceforth $0<p<1$ and $p\ne1/2$. For fixed $j>0$ the identity $s_2(2^k-j)=k-s_2(j-1)$ gives $b_{2^k-j}\to0$ while $b_{2^k}=b_1>0$. By [Breuer and Simon, Theorem 1.6](https://arxiv.org/pdf/1002.0823#page=5), the bounded coefficients of $B(w)=\sum_{i\ge1}b_iw^i$ give a strong natural boundary on the unit circle. Writing $A(z)=\sum_{n\ge1}a_nz^n$ and $D(z)=\sum_{n\ge1}(c_n-c_\infty)z^n$, we have
$$
 \begin{aligned}
 A(z)&=\tfrac12 B(pz)+\frac{pz}{2(1-pz)}-\frac{p^3z}{1-p^2z},\\
 D(z)&=\frac{p^2z}{1-pz}+\frac{1-(1-q^2)z}{1-z} A(z)-\frac{c_\infty z}{1-z}.
 \end{aligned}
$$
The pole at one cancels since $c_\infty=q^2A(1)$. The bounds on $R_n$ give radius $1/p$. Every open arc of that circle contains a smaller closed arc of positive length avoiding all rational poles and zeros. On its inner radial neighborhood one can solve for $B(pz)$ with bounded multipliers and bounded additive term. A uniform radial integral bound for $|D|$ on the original arc would contradict the strong natural boundary for $B$.

In fact for every fixed sum $S_n=\sum_i d_i\lambda_i^n$ we have
$$
 \limsup_{n\to\infty}|R_n-p^{-n}S_n|\ \ge\ p(1-2p)^2/4 .
$$
The sequence $b_n$ tends to zero in natural density. Among $0\le n<2^k$ only $O_m(k^m)$ indices have at most $m$ binary ones, which suffices also for intermediate cutoffs by comparison with the next power of two. Truncating the geometric tail in $R_n$ therefore gives $R_n\to 3p/2$ in density. Yet $b_i\le b_1$ for $i\ge1$, so $\liminf_k R_{2^k}\ge3p/2+pb_1/2$.

If the limsup error $e$ is finite, no surviving base can have modulus larger than $p$. Divide by the largest normalized modulus to the $n$th power and use the mean-square argument above. Thus $p^{-n}S_n$ differs by $o(1)$ from a finite sum of unit phases $V_n$. Each neighborhood of each attained phase vector is visited with bounded gaps. Indeed the orbit closure is a compact subgroup of a torus (positive powers approach the identity by the pigeonhole principle and hence approximate inverses). Translates of the neighborhood by inverse nonnegative powers cover this group, so finitely many suffice. Consequently $|V_n-3p/2|\le e$ everywhere, as a strict violation would recur on a set of positive lower density. Comparison at the powers of two gives $2e\ge pb_1/2$.

## Reproduction

In the code directory use Node.js and Python 3.10 or later.

```
node short-markers.cjs
node cellular.cjs
python rule-density.py
```

The first command checks 30,720 time slices on periodic inputs, all 524,288 radius-nine windows and 21 factorial-moment counts under the fair law. The second compares 24,576 time slices of the symmetric construction with walk matching and all 174,760 elementary input words for times one through eight with the deterministic formula. The observation horizons in the periodic walk tests are shorter than the circumference.

The third program independently verifies the Bernoulli formula as an identity in $p$. Iterate the Boolean update on all $2^{2n+1}$ words, recording how many accepted words $N_j$ have weight $j$. The coefficient of $p^k$ on the enumeration side is
$$
 \sum_{j=0}^k(-1)^{k-j}\binom{2n+1-j}{k-j}N_j .
$$
On the formula side expand each $(1-2p)^{2^{s_2(i)}}$ with integer binomial coefficients. Its positive-degree coefficients are even and the exponent is even, so neither the absolute value nor division by two introduces rounding. Convolve with the coefficients of $(1-p)^2$ only for the terms $i<n$. At times one through nine the two computations agree on 108 coefficients from 699,048 inputs. This checks the boundary term $a_n$ separately from the sum over earlier times. The asymptotic assertions use the infinite-sequence arguments above.
