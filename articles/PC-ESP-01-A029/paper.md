# Admissible side lengths of balanced Steinhaus triangles modulo eight

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A029

A balanced triangle modulo eight exists exactly for $n\equiv0,-1\pmod{16}$. Four direct progressions and two obtained by adding one row cover all admissible sides, with two small exceptions handled individually.

A Steinhaus triangle of side $n\ge1$ over $\mathbb Z/m\mathbb Z$ has a top row of $n$ entries. Taking adjacent sums gives each subsequent row, shortening by one each time. Balance means that all $m$ residues occur equally often, so $2m\mid n(n+1)$ is necessary. We call such a side admissible. For the distinction between infinitely many sides and every admissible side see [Chappelon](https://arxiv.org/html/2508.05159v1#S1). All coordinates below start at zero.

[Hanfeng Lin, electronic supplement, Proposition S1](https://hexagonmath.org/pdf/2612.01894v1#page=70) gives complete classifications for moduli six, eight, ten and twelve using periodic words. We give explicit certificates for the indicated modulus here. We do not claim priority for the classification.

Consecutive integers are coprime, so the factor sixteen divides just one of them whenever the area is divisible by eight. This proves necessity.

## A finite test for infinite progressions

Suppose $s,Q$ are periodic words of periods dividing $P$ and $L,R$ are vectors of length $w$ padded by zero. Let $D$ take adjacent sums on a periodic word and $A$ take adjacent sums on a zero-padded vector. Suppose
$$
D^P s=s,\qquad D^d Q=0,\qquad A^P L=L,\quad A^P R=R.
$$
Use the top row $y_j=s_j+Q_j+L_j+R_{n-1-j}$ for $0\le j<n$, all entries reduced modulo $m$. At nonnegative coordinates $i+j+h=n-1$ the entry is
$$
G(i,j,h)=(D^i s)_j+(D^iQ)_j+(A^i L)_j+(A^i R)_h .
$$
Indeed this holds in row zero, and the two parents of $(i,j,h)$ are $(i-1,j,h+1)$ and $(i-1,j+1,h)$. This also explains why the right vector is counted inward from the opposite end.

For one residue let $F(i,j,h)$ be its indicator and $H(n)$ its count. The array is independent of $n$ and has period $P$ in each coordinate once that coordinate reaches $d,w,w$ respectively. Along $i$ use the four operator identities. Along $j,h$ use the word periods and zero padding. Therefore as formal power series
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

## Four direct progressions

Here $P=48$, $d=w=8$. Repeat $s$ every twelve positions and $Q$ every sixteen. These are digit strings including any initial zeros. Select the record with $n=b+48k$ for $k\ge0$.
$$
\begin{array}{c|cccc}
b&s&Q&L&R\\
31&\mathtt{516023701430}&\mathtt{3556731431527710}&\mathtt{04626442}&\mathtt{04262446}\\
32&\mathtt{730057154673}&\mathtt{7715335177153351}&\mathtt{74670000}&\mathtt{70720000}\\
47&\mathtt{215074507360}&\mathtt{3732515473761510}&\mathtt{64264042}&\mathtt{24624046}\\
63&\mathtt{000172341653}&\mathtt{1132173415361330}&\mathtt{04244622}&\mathtt{04644266}
\end{array}
$$
The four operator identities above hold for every row of the table. For odd $b$ we also have $R=3L$ modulo eight. Direct summation gives the following counts of each residue.
$$
\begin{array}{c|rrr}
b&k=0&k=1&k=2\\
31&62&395&1016\\
32&66&405&1032\\
47&141&570&1287\\
63&252&777&1590
\end{array}
$$
The numerator degree bound is 165 and the threshold is 23. Every base side is large enough. The finite test proves the four progressions.

## Adding one row

For $b=47,63$ insert a new top row $x$ of length $n+1$ above $y$ by setting
$$
x_{j+1}=y_j-x_j\pmod8,\qquad
x_0=\begin{cases}
0&b=47,\\
3&b=63,\ k\text{ even},\\
2&b=63,\ k\text{ odd}.
\end{cases}
$$
Its adjacent sums recover $y$. It remains to verify uniformity of $x$. For the four starting sides $n=47,95,63,111$, the multiplicities per residue in $x$ are $6,12,8,14$ and the entries $x_8$ are $4,4,6,5$ respectively.

At fixed parity of $k$, increasing $n$ by 96 inserts a segment of 96 symbols in $y$ beginning at position eight. Its entries are $s_j+Q_j$ for $8\le j<104$. There is no left correction there and the old suffix, including its right correction, moves by 96, a common period. For each of the four initial values of $x_8$ the recursion gives $x_{104}=x_8$ and exactly twelve copies of each residue among $x_8,\ldots,x_{103}$. Thus the old suffix of $x$ is recovered intact and the new row remains uniform indefinitely.

At sides 15 and 16 take the words $\mathtt{754100547003475}$ and $\mathtt{6314302006014312}$, with counts 15 and 17 per residue. The classes modulo 48 covered are now $0,15,16,31,32,47$, including their first positive representatives. Run **node code/triangle-07.cjs** for the operator identities, all initial triangles, the extension segments and extra periods through $k=5$. For the entry with $b=32$ the eight-term period of $Q$ is $\mathtt{77153351}$. Adjacent sums give $(D^i Q)_0=7,6,6,4$ for $i=0,1,2,3$ respectively, and $D^4 Q=0$. Since these columns evolve to the right by the difference of the vertical shift and the identity, this is the same boundary correction as in the strip proof in [companion note PC-ESP-01-A028](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A028/paper.md).
