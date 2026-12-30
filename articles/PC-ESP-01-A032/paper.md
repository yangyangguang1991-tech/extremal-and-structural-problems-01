# Balanced Steinhaus triangles at three odd primes

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A032

We construct balanced Steinhaus triangles at every admissible side modulo seventeen. For $n\equiv-1\pmod{17}$ a finite difference reduces the problem to 48 counts. A second argument reduces this to sixteen by treating the boundary strips separately. We also give alternative certificates for the known classifications modulo eleven and thirteen.

A Steinhaus triangle of side $n\ge1$ over $\mathbb Z/m\mathbb Z$ has a top row of $n$ entries. Taking adjacent sums gives each subsequent row, shortening by one each time. Balance means that all $m$ residues occur equally often, so $2m\mid n(n+1)$ is necessary. We call such a side admissible. For the distinction between infinitely many sides and every admissible side see [Chappelon](https://arxiv.org/html/2508.05159v1#S1). All coordinates below start at zero.

## Scope and earlier results

[Chappelon, Theorem 3.4](https://arxiv.org/html/2508.05159v1#S3.Thm4) treats $p\mid n$ and $3p\mid n+1$ for odd $p$. [Hanfeng Lin, electronic supplement, Theorems S1 and S4](https://hexagonmath.org/pdf/2612.01894v1) gives the direct formula and classifies eleven and thirteen. We include the formula with a complementary-list proof and give five alternative families for those two primes. For seventeen the construction below combines periodic coefficients with corrections at both ends. We make no claim of priority. The special case $n\equiv1\pmod3$ also appears in [companion note PC-ESP-01-A027](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A027/paper.md).

## The direct formula

For $i+j+h=n-1$ with nonnegative coordinates let $c=(2j+h)\bmod3$. Take $u=1$ when $3\mid n$ and zero otherwise. Use
$$
(-1)^i g_u(i,j,h),\qquad
g_u(i,j,h)=(j-h,\ h-i+u,\ i-j-u)_c.
$$
The index starts at zero. If one increases a single coordinate in a fixed triple of coordinates, the three possible new values of $g_u$ add to zero. Indeed the indices are $c,c+2,c+1$ modulo three and substitution gives cancellation in all cases. This gives the adjacent-sum rule after the sign change. Reflection interchanging $j,h$ reverses the sign of $g_u$, so row signs can be ignored in the counts.

If $3\nmid n$, cycling the coordinates advances $c$ by $n-1$ modulo three. It also rotates the list of differences by one place. Thus the entry chosen from the original list advances by $n$ modulo three and runs through all three differences around an orbit. Fixed triples have all differences zero. The histogram is the same as for $j-h$ throughout the triangle.

The differences on a row of length $t$ are $1-t,3-t,\ldots,t-1$. Every complete block of $p$ terms is uniform. A remainder of size $d=t\bmod p$ matches the list of length $d$ modulo $p$. It concatenates with the list of length $p-d$ to a complete progression since $1+d\equiv1-(p-d)\pmod p$. All nonzero remainder sizes occur equally often if $p\mid n$ or $p\mid n+1$, proving balance.

When $3\mid n$ and $p\mid n$, dropping the first row gives the preceding construction at side $n-1$ up to overall sign, since $g_1(i+1,j,h)=g_0(i,j,h)$. In the top row of side $n=3t$, positions $3a,3a+1,3a+2$ have values $-3a-1,6a+3,-3a-2$ modulo $p$ for $0\le a<t$. As $p$ is coprime to six and divides $t$, each list is uniform. This finishes the direct cases.

## A finite test for infinite progressions

Let $P,d,w$ be positive integers. Suppose $s,Q$ are periodic words of periods dividing $P$ and $L,R$ are vectors of length $w$ padded by zero. Let $D$ take adjacent sums on a periodic word and $A$ take adjacent sums on a zero-padded vector. Suppose
$$
D^{P+d}s=D^ds,\qquad D^d Q=0,\qquad A^P L=L,\quad A^P R=R.
$$
Use the top row $y_j=s_j+Q_j+L_j+R_{n-1-j}$ for $0\le j<n$, all entries reduced modulo $m$. At nonnegative coordinates $i+j+h=n-1$ the entry is
$$
G(i,j,h)=(D^i s)_j+(D^iQ)_j+(A^i L)_j+(A^i R)_h .
$$
Indeed this holds in row zero, and the two parents of $(i,j,h)$ are $(i-1,j,h+1)$ and $(i-1,j+1,h)$. This also explains why the right vector is counted inward from the opposite end.

For one residue let $F(i,j,h)$ be its indicator and $H(n)$ its count. The array is independent of $n$ and has period $P$ in each coordinate once that coordinate reaches $d,w,w$ respectively. Along $i$ apply $D^{i-d}$ to the first two identities when $i\ge d$ and use periodicity of the two endpoint vectors. Along $j,h$ use the word periods and zero padding. Therefore as formal power series
$$
\sum_{n\ge1}H(n)z^{n-1}
=\sum_{i,j,h\ge0} F(i,j,h)z^{i+j+h}
=\frac{B(z)}{(1-z^P)^3},\qquad \deg B\le3P+d+2w-3 .
$$
In a coordinate with threshold $v$, take the terms below $v$ individually and start geometric progressions at $v,\ldots,v+P-1$. Clearing the denominator in that coordinate contributes degree at most $v+P-1$ in either case. The coefficient at exponent $n+3P-1$ now gives, for $n\ge d+2w-1$,
$$
H(n+3P)-3H(n+2P)+3H(n+P)-H(n)=0.
$$
The balance target $n(n+1)/(2m)$ satisfies this identity as a quadratic. For a progression starting at or above the threshold it suffices to check its first three sides.

## Five families for eleven and thirteen

For $p=11,13$ it remains to handle $3\mid n$ with $p\mid n+1$. In the finite test take $m=p$, $n=b+Pk$ for $k\ge0$, $R=-L$ and $w$ equal to the length of $L$. Extend $s,Q$ periodically with period $P$.

For the first three records take $r=j\bmod3$ and put
$$
s_j=(1,-2,1)_r j+(c,b-1,1-b-c)_r .
$$
The word $Q$ repeats the indicated list. The final triple in each record gives the multiplicity per residue at $k=0,1,2$.

- For $(p,b,P,c,d)=(11,21,66,1,10)$ use $L=(0,8,5,5,8,7)$ with counts $(21,348,1071)$ and
$$
Q=(0,4,7,7,4,4,7,7,4,0,0,0,7,4,4,7,7,4,4,7,0,0).
$$
- For $(11,54,66,7,1)$ use $Q=(2,9)$ and $L=(10,4)$ with counts $(135,660,1581)$.
- For $(13,12,78,2,1)$ use $Q=(7,6)$ and $L=(6,5)$ with counts $(6,315,1092)$.

For the other two records take $p=13$, $P=156$, $L=(8)$, $d=2$ and
$$
s_j=2j+1-b+X_{j\bmod12},\qquad Q_j=(-1)^j v(2j+1-b).
$$
- At $b=51$ use $X=(9,0,4,5,11,7,8,0,5,6,2,8)$ and $v=3$ with counts $(102,1656,5082)$.
- At $b=129$ use $X=(1,5,6,5,0,8,7,8,12,0,0,0)$ and $v=6$ with counts $(645,3135,7497)$.

The four operator tests hold for each of these five records. In fact $D^P s=s$ in all five cases. The starting sides are all at least $d+2w-1$. For eleven the remaining class is 21 modulo 33, split into 21 and 54 modulo 66. For thirteen it is 12 modulo 39. This splits into 12 and 51 modulo 78, and the latter into 51 and 129 modulo 156. Thus every admissible side is covered. Necessity follows since the odd prime dividing $n(n+1)$ must divide one of its factors.

## All admissible sides modulo seventeen

**Theorem.** A balanced Steinhaus triangle of positive side $n$ exists over $\mathbb Z/17\mathbb Z$ if and only if $n\equiv0,-1\pmod{17}$.

Divisibility proves necessity, and the direct formula covers $17\mid n$. Suppose $17\mid n+1$. Write $n=r+272t$ uniquely with $r=17k-1$, $1\le k\le16$ and $t\ge0$. The construction uses a periodic slope and offset as in [Lin, Lemma S1](https://hexagonmath.org/pdf/2612.01894v1#page=71), with additional changes at the two ends. We give the extension argument for these changes.

Choose the row indexed by $k$ in the table. Read each symbol of $W$ and $U$ as one residue from left to right, with A through G denoting 10 through 16. All other columns use decimal integers. Let $L_0=a$, $L_1=b$ and $L_j=0$ for $j\ge2$. Use
$$
s_j=(2j+1-r)W_{j\bmod4}+U_{j\bmod16},\qquad
y_j=s_j+L_j-L_{n-1-j}.
$$
Here $s$ has period $P=272$. Write $T$ for the forward shift and $D=I+T$. Since $(T^{16}-I)s$ is the four-periodic word $32W$, we have $(T^{16}-I)^2s=0$. In characteristic seventeen,
$$
D(D^{16}-I)=D^{17}-D=T(T^{16}-I).
$$
Squaring gives $D^2(D^{16}-I)^2s=0$. Multiplying by $(D^{16}-I)^{15}$ yields $D^{274}s=D^2s$. On the left endpoint vector $A^iL=(a+ib,b)$, so $A^{272}L=L$. The same holds for $-L$. Thus the finite test applies with $d=w=2$, $Q=0$ and $R=-L$. The required threshold is 5 and the smallest starting side is 16.

One can reduce the number of starting counts from three to one per progression. The following argument also explains the role of the second boundary symbol.

## A test using only the first side

The table admits a second verification. We adapt the three directions in [Lin, Lemma S1](https://hexagonmath.org/pdf/2612.01894v1#page=71) to the two corrected symbols at each end. Put $W_i^* = D^i W$ on the four-periodic word. For every row of the table the following finite conditions hold, with subscripts on $U,W$ taken periodically.
$$
\begin{aligned}
 W_{r-1-j}&=W_j,\qquad U_{r-1-j}=-U_j &&(0\le j<16),\\
 (W_i^*)_j&\ne0,\qquad 2(W_i^*)_1+b\ne0 &&(0\le i\le16,\ 0\le j<4).
\end{aligned}
$$
They can be checked by four cyclic additions per step. Since $D^{17}=D$ on words of period dividing 16, the nonvanishing conditions persist. Reflection about the center of the top row negates every entry. This property is inherited by adjacent sums.

First consider the uncorrected entries $C(i,j)=(D^is)_j$. The binomial theorem gives
$$
C(i,j)=(D^iU)_j+(2j+1-r)(W_i^*)_j+2i(W_{i-1}^*)_{j+1},
$$
where the last term is omitted at $i=0$. A horizontal step of 16 adds $32(W_i^*)_j$. For $i\ge2$ a vertical step of 16 adds $32(W_{i-1}^*)_{j+1}$, and a step of 16 down and 16 to the left adds $-32(W_{i-1}^*)_j$. Each increment stays fixed on repetition. Hence every segment of length 272 in these directions, starting in the specified range and staying at nonnegative indices, is uniform. Indeed it splits into sixteen arithmetic progressions of length seventeen with nonzero differences.

Split the triangle into the interior $j,h\ge2$, two strips where just one of $j,h$ is below two, and four corner cells where both are below two. The interior has side $n-4$ and uses $C$ alone. Increasing $n$ by 272 extends each old interior row by a uniform segment and adds a triangle of side 272 starting at row $n-4$. Shifting this last triangle by one place horizontally removes a full vertical segment and adds a full diagonal segment. Its histogram therefore stays fixed. Averaging over 272 horizontal translates gives a uniform histogram by horizontal uniformity.

In the left strip, each fixed $j=0,1$ gains a vertical segment of length 272 starting at $i=n-j-2\ge2$. At $j=1$ the correction is constant. At $j=0$ the step of 16 now adds $16(2(W_{i-1}^*)_1+b)$, still nonzero. The right strip follows by reflection. For the four corner cells only $i$ changes, by a full period starting at $i\ge n-3$. These cells retain their values. Thus each extension adds a uniform histogram, and the first side in every record suffices.

## Choosing and checking the coefficients

The search used reflection to reduce the number of parameters. At a fixed $r$ we paired indices $j$ and $r-1-j$ modulo 16. We chose opposite offsets on a pair and zero on a fixed point. The slopes were equal on reflected indices modulo four. It was enough to count one member of each pair in a row and combine opposite nonzero residues, since the central entry of any odd row is zero.

A change of $a$ affects only the first and last columns of the triangular array. A change of $b$ affects at most the first two and last two columns. We could therefore vary the endpoints without recounting the interior. Only the certificates enter the proof. Checking the full triangle avoids assumptions about the success or exhaustiveness of the search.

## Certificates for seventeen

The last three columns give the common counts per residue at $t=0,1,2$. The offsets are read as strings, so leading zeros matter. For instance, $k=9$ gives $r=152$, slopes $(12,7,7,12)$ and endpoint corrections $(15,13)$ on the left. At this first side $152\cdot153/34=684$ entries of each residue are required.
$$
\begin{array}{rccrrrrr}
 k & W & U & a & b & H_0 & H_1 & H_2\\ \hline
 1 & \mathtt{1111} & \mathtt{33363CCE355EBEEE} & 1 & 6 & 8 & 2448 & 9240\\
 2 & \mathtt{B8B8} & \mathtt{090358C50C59CE08} & 5 & 7 & 33 & 2745 & 9809\\
 3 & \mathtt{1111} & \mathtt{98492D4598CD4F8D} & 13 & 3 & 75 & 3059 & 10395\\
 4 & \mathtt{1111} & \mathtt{0000000000000000} & 0 & 0 & 134 & 3390 & 10998\\
 5 & \mathtt{1111} & \mathtt{93E8B63106B0GEB6} & 5 & 6 & 210 & 3738 & 11618\\
 6 & \mathtt{7C7C} & \mathtt{2F02FE21G60B1GF3} & 9 & 11 & 303 & 4103 & 12255\\
 7 & \mathtt{1111} & \mathtt{B3E3E64G66D4BB1D} & 2 & 3 & 413 & 4485 & 12909\\
 8 & \mathtt{1111} & \mathtt{0000000000000000} & 0 & 0 & 540 & 4884 & 13580\\
 9 & \mathtt{C77C} & \mathtt{0064DB009B6D4B68} & 15 & 13 & 684 & 5300 & 14268\\
 10 & \mathtt{B8B8} & \mathtt{C85A07C957D70A4A} & 13 & 12 & 845 & 5733 & 14973\\
 11 & \mathtt{1111} & \mathtt{G412G1FGD1EB7A63} & 6 & 5 & 1023 & 6183 & 15695\\
 12 & \mathtt{1111} & \mathtt{0000000000000000} & 0 & 0 & 1218 & 6650 & 16434\\
 13 & \mathtt{1111} & \mathtt{A439289F8ED79008} & 13 & 12 & 1430 & 7134 & 17190\\
 14 & \mathtt{B8B8} & \mathtt{0E1F240DF2G30G01} & 9 & 14 & 1659 & 7635 & 17963\\
 15 & \mathtt{1111} & \mathtt{37A6224DFFB7AEE3} & 0 & 3 & 1905 & 8153 & 18753\\
 16 & \mathtt{1111} & \mathtt{0000000000000000} & 0 & 0 & 2168 & 8688 & 19560
\end{array}
$$
For a finite verification, initialize seventeen counters to zero at each of these three sides. Form the displayed top row. While the row is nonempty, increment the counter of each entry once and replace the row by its adjacent sums modulo seventeen. For each table row all seventeen counters equal the indicated $H_t=n(n+1)/34$. This uses only integer arithmetic. The recurrence extends the equality for each residue to every $t\ge0$, completing the proof.

For an independent calculation of any row one can use the identity
$$
\prod_{\ell=0}^2(1+z^{17^\ell})^{i_\ell}=(1+z)^i\quad\text{in }\mathbb F_{17}[z],\qquad
i=i_0+17i_1+289i_2 .
$$
Here $i_\ell$ are the base-seventeen digits of the row index. Three digits suffice through the fourth tested side of every progression. Substitute the shift for $z$ and keep the first $n-i$ entries. This evaluates the row from the top independently of any computed preceding row.

## Reproduction

From the article directory run **node code/triangle-primes.cjs** for eleven and thirteen. It checks the operator identities, thresholds, six sides per progression, coverage over a full common period and thirty direct cases per prime. Run **python -B local-tests.py** with assertions enabled. It checks the smaller primes by binomial convolution and each of the sixteen records at seventeen by cyclic iteration, reflection, nonvanishing tests and direct counting. The fourth side of each progression at seventeen is a redundant check.
