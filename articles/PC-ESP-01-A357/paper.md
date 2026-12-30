# Finite exclusions for original exponents and enumeration of complete cycles

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A357

**Abstract.** A search through 4096 rules out vanishing with positive exponents summing to less than the modulus. A different computation, followed by an analytic recurrence, classifies single doubling cycles under a representative budget of three halves at every modulus. The two conclusions have different hypotheses. For a larger finite range see [companion note PC-ESP-01-A372](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A372/paper.md).

## Two questions on cancellation

Let $q\ge2$, $1\le u_1<\cdots<u_n<q$, $(u_i,q)=1$ and $v_i\in\mathbb Z$. For $\zeta=e^{2\pi i/q}$ consider the implication

$$
 \sum_{i=1}^n\frac{\zeta^{v_i}}{1-\zeta^{u_i}}=0
 \quad\Longrightarrow\quad
 \sum_{j\in J}u_j\equiv0\pmod q\quad\text{for some nonempty }J.
$$

The full set is allowed. This implies [Graham and O'Bryant, Conjecture 5.1](https://mathweb.ucsd.edu/~ronspubs/05_02_fraenkel_tiling.pdf#page=20) because the sum of a nonempty subset is a positive multiple of $q$. Under the zero-sum prohibition in [their Conjecture 6.1](https://mathweb.ucsd.edu/~ronspubs/05_02_fraenkel_tiling.pdf#page=21) it precludes the antecedent. We use the stronger implication as our target.

The lower bound $\sum u_i\ge q$ is attained for every $n\ge2$. Take $q=2^n-1$, $u_i=2^{i-1}$, $v_i\equiv u_i/2\bmod q$ by modular division. The identity $w/(1-w^2)=1/(1-w)-1/(1-w^2)$ with $w=\zeta^{v_i}$ telescopes since doubling permutes these exponents. This construction does not classify equality.

One term cannot cancel. Two cancelling terms have equal denominator magnitudes, so distinct exponents must be complementary. Any complementary pair suffices for the conclusion. Otherwise the exponents give distinct unit classes up to sign, $X=\{|u_i|_q\}$, and a counterexample requires $n\ge3$. Applying the cyclotomic automorphism $\zeta\mapsto\zeta^{u_i^{-1}}$ and the triangle inequality gives the row system used below.

## Rows indexed by denominators

Let $A$ be a nonempty set of distinct unit classes modulo $q$ up to sign. Represent them by $1\le x<q/2$ and write $|u|_q$ for the nonnegative distance of $u$ to $q\mathbb Z$. With modular division set

$$
 r_{xy}=|y/x|_q,\qquad w_q(r)=\frac{\sin(\pi/q)}{\sin(\pi r/q)},\qquad
 S_x=\sum_{y\ne x}w_q(r_{xy}),\qquad H_x=\sum_{y\ne x}1/r_{xy}.
$$

All sums are over $A$ unless indicated otherwise. Within a row the labels $r_{xy}$ are distinct. The row index is the denominator of the modular ratio. Inverting all vertices transposes the matrix but need not preserve the sum of representatives. In particular the subcritical result of [Tan and Zhang, Theorem 4.2](https://arxiv.org/pdf/2609.01570v2#page=10) concerns the opposite orientation with an additional size condition. In their acknowledgments, Graham and O'Bryant credit Greg Martin with the main idea of Lemma 4.5. For the Fourier method and its application to coverings, see [Graham and O'Bryant, Lemma 4.5](https://arxiv.org/pdf/math/0407306#page=19).

## Searching for an exponent sum below the modulus

If the positive exponents total less than $q$, there can be no complementary pair. With $A=\{|u_i|_q\}$, the necessary constraints become $\sum A\le q-1$, $|A|\ge3$, $S_x\ge1$. For $7\le q\le4096$ the following calculation leaves precisely $q=2^k-1$, $A=C_k(1)$. The sum of these representatives is $q-1$, so every exponent must be the least absolute representative taken positively. The step from $2^{k-2}$ to $2^{k-1}-1$ is negative doubling. But the exact row sum is one as proved below. In the conjugate of exponent $h=u_i^{-1}$ equality requires the next term divided by the current term to be negative real, whereas the negative doubling gives

$$
 -\frac{\exp(\pi i(2h(v_{i+1}-v_i)+3)/q)}{2\cos(\pi/q)} .
$$

The odd numerator in the angle forbids this. Thus the positive sum bound of Conjecture 5.1 holds throughout this finite range. We do not deduce the stronger subset implication here.

## A decreasing search with an upper bound

Set $M=10^8$ and $U_r=\lceil3q^2 M/(r(3q^2-5r^2))\rceil$. The inequality $\sin t\ge t-t^3/6$ and $\pi^2<10$ give $Mw_q(r)\le U_r$. Set $\lambda=\lceil M/(4q)\rceil$. Choose vertices in descending order, so any extension has a unique next maximum. For an already selected row $x$, let $s$ be the sum of the integer weights to the other selected vertices, $D$ the remaining budget and $h$ the upper bound on available representatives. A valid upper bound on the completed score is

$$
 s+\lambda D+
 \max_{\substack{0\le t_y\le1\\\sum y t_y\le D}}\sum_{y\le h}t_y(U_{r_{xy}}-\lambda y)_+ .
$$

Only available units are used. Charge $\lambda y$ for each included vertex, drop negative residuals and relax inclusion to fractional choice. Sorting by residual per unit of cost fills this fractional knapsack optimally by pairwise exchange. Prune only below $M$. Monotonicity in $h$ allows binary search for the smallest feasible next maximum for each old row. For a new vertex also test its row on smaller candidates. A passing set is still extended if possible. The preliminary size and cost tests require only that there remain enough smaller units to reach three terms.

The C# search uses checked arithmetic and lists only positive residuals. For a fixed unit $r\ge2$ enumerate $y$ in increasing order until $U_r\le\lambda y$, recovering $x=|y/r|_q$. This visits each positive pair once. Summing all positive residuals for $y<x$ without further constraints is another valid preliminary bound. The Node.js implementation instead forms dense rows $r\mapsto |rx|_q$ for $q\le1024$, tests the unpriced fractional problem directly and checks the rounded weights against both adjacent integer products.

$$
\begin{array}{l|r|r|r|r}
 \text{range}&\text{nodes}&\text{choices}&\text{tests}&\text{depth}\\\hline
 7\text{ to }4096&8568440&577119707&669616676&12\\
 7\text{ to }1024&206300&7284982&15963094&10
\end{array}
$$

The two lists of preliminary survivors agree on all 1018 common moduli. Across 4090 moduli the longer search leaves 18 sets. Ten are the minus cycles of lengths 3 through 12. Seven are the plus cycles of lengths 5 through 11, whose exact rows fall below one. The last is $\{1,2,3,4\}$ at 11. Its row at three has ratios $3,4,5$ and sine sum at most $0.967136742208932620$. The interval routine uses the opposite convention, so the comparison first inverts every representative. For a direct rejection use $\sin(t)/t\ge1-t^2/6+t^4/130$ at $t=r\pi/11$ and $\sin(\pi/11)/(\pi/11)\le1-(\pi/11)^2/6+(\pi/11)^4/120$ with $3.14159<\pi<3.14160$.

Recreate the long enumeration in the code directory with Python and PowerShell 7. Run the two Node.js commands to regenerate the dense table and check the supplied records. Compare regenerated JSON to the supplied outputs before using those records as inputs.

```
python -B reconstruct.py --all
node 174-dense.cjs
node 174-compare.cjs
```

## Comparing the two weights

For $1\le r\le q/2$ one has

$$
 \frac1r\le w_q(r)\le\frac1r+\frac{5r}{2q^2}\le\frac1r+\frac5{4q}.
$$

The first bound follows from $|\sin(rt)|\le r|\sin t|$ for integral $r$. Put $v=(r/q)^2$, $t=\pi r/q$. The alternating series gives $\sin t/t\ge1-t^2/6+t^4/130$ since $1/120-(\pi/2)^2/5040>1/130$. Using $\pi^2<10$ and $\pi^4>90$, this is at least $1-5v/3+9v^2/13$. Multiplication by $1+5v/2$ gives an excess of $v(65-271v+135v^2)/78$, nonnegative up to $v=1/4$ by direct substitution and monotonicity of the quadratic. Thus $\sum A\le bq$ implies $|A|\le\sqrt{2bq}$ and $S_x-H_x\le 2\sqrt{b/q}$. We also use $w_q(r)\le\pi/(2r)<2/r$ by concavity.

## Orbits under a budget of three halves

Write $C_k(m)=\{|m2^j|_q:0\le j<k\}$. A complete cycle has $k$ distinct vertices, $2^k\equiv\pm1\bmod q$, and we use $m$ for its smallest representative. With $k\ge3$, $\sum C\le3q/2$ and the row bound $S_x\ge1$ computed on $C$ alone, the list is

$$
\begin{array}{c|c|c|c}
 q&m& k&\sum C\\ \hline
 2^k-1&1&k\ge3&q-1\\
 2^k-1&3&k\ge5\ \text{odd}&3(q-3)/2\\
 (2^k-1)/3&1&k\ge6\ \text{even}&3(q-1)/2\\
 (2^k+1)/3&1&k\ge5\ \text{odd}&3(q-1)/2
\end{array}
$$

The first two have row sum one and the other two have row sum strictly greater than one.

## Running the cycle backwards

Suppose first that $k\ge32$. List successive inverse doublings as $x_0,\ldots,x_{k-1}=m$. By minimality of $m$ and the two possibilities for a preimage,

$$
 x_0=(q-m)/2,\quad x_j=x_{j-1}/2+e_j,\quad
 e_j\in\{0,q/2-x_{j-1}\}.
$$

Therefore $x_1=(q+\delta m)/4$ with $\delta=\pm1$, and

$$
 \sum C=(q-m)(1-2^{-k})+
 \sum_{j=1}^{k-1}2(1-2^{j-k})e_j .
$$

Here $m/q\le3/64$. The first term divided by $q$ is at least $(1-3/64)(1-2^{-32})$. If the first nonzero correction from index two onwards has $3\le j\le k-2$, it adds at least $(3/2)(3/8-3/512)q$ since $x_{j-1}\le(q+m)/8$. These bounds exceed the budget together. At the last index a correction would give $m>q/4$. A correction at index two gives $x_2=(3q-\delta m)/8$. Any further correction makes the combined addition at least

$$
 \left[2(1-2^{-30})(1/4-3/256)+1/8-3/512\right]q ,
$$

again impossible. With only ordinary halvings from index two, $2^km=q+\delta m$ forces $m=1$ by coprimality. With a correction at index two followed by ordinary halvings, $2^km=3q-\delta m$ forces $m\mid3$ and the sum is $m(2^{k-2}-1)+x_1+x_0=3(q-m)/2$.

For $q=2^k\pm1$ the rows are independent of the initial unit. Writing $a=\pi/q$ and telescoping $\csc t=\cot(t/2)-\cot t$ gives

$$
 \sin a\sum_{j=1}^{k-1}\csc(2^ja)=
 \begin{cases}1,&q=2^k-1,\\ 2\cos a-1,&q=2^k+1.\end{cases}
$$

This excludes the plus sign. In the minus family the ordinary powers give sum $q-1$, and $m=3$ requires odd $k$. In that case the first $k-2$ representatives are $3\cdot 2^j$ for $0\le j\le k-3$, followed by the distances of $3\cdot2^{k-2}$ and $3\cdot2^{k-1}$ to the nearest multiple of $q$. These give the displayed minimum and sum for $k\ge5$.

For the two quotient families $2^{k-2}<q-1$ and $q+1<2^{k-1}<2q-1$ in the listed ranges. Thus the first return up to sign occurs at $k$. Folding the last two powers gives the displayed sum and $|2^{k-1}|_q=(q-1)/2$. The row is at least $1-2^{2-k}+2/(q-1)>1$ by the integral multiple inequality for sine applied to the first $k-2$ powers and the last representative. The row is also $1+O(1/q)$ since the last two distances are of order $q$ and the errors for the preceding powers are bounded by $5\sum_{j\le k-3}2^j/(2q^2)$.

## Checking shorter cycles

For $3\le k\le31$ the recurrence has at most five entries above $q/4$ that arise from a reflected preimage, including $x_0$. Indeed six would exceed $3q/2$. Write $x_j=(c_jq+s_jm)/2^{j+1}$, starting at $(1,-1)$. Halving preserves the pair and reflection sends it to $(2^j-c_{j-1},-s_{j-1})$. Enumerate up to four further reflections. Since $x_{k-1}=m$, reducing $c_{k-1}/(2^k-s_{k-1})$ recovers $m/q$ uniquely. Iterate forward on each reduced pair to test exact return time, minimum and sum. All integers here are below $2^{40}$.

Run **node 174-orbit.cjs** in the code directory. Among 206364 words, 114 pass. The six regular cases are $m=1,3$ at $2^k\pm1$ when the minimum and unit tests permit them, and $m=1$ at $(2^k\pm1)/3$. The sole additional cycle has $q=33$, $m=5$, $k=5$, sum 49 and representatives $5,7,10,13,14$. It too has the deficient row of the plus family. The saved output lists all lengths by type.
