# An additional family of side lengths for odd moduli

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A027

For odd $m$, sides $n\equiv1\pmod3$ with $m\mid n$ or $m\mid n+1$ admit a balanced triangle. We give a direct proof using cyclic permutation of three coordinates and complementary arithmetic progressions.

A Steinhaus triangle of side $n\ge1$ over $\mathbb Z/m\mathbb Z$ has a top row of $n$ entries. Taking adjacent sums gives each subsequent row, shortening by one each time. Balance means that all $m$ residues occur equally often, so $2m\mid n(n+1)$ is necessary. We call such a side admissible. For the distinction between infinitely many sides and every admissible side see [Chappelon](https://arxiv.org/html/2508.05159v1#S1). All coordinates below start at zero.

## A cyclic construction for odd moduli

Let $m$ be odd, $n\equiv1\pmod3$, and suppose $m\mid n$ or $m\mid n+1$. Write $i+j+h=n-1$ with all coordinates nonnegative. The row number is $i$ and $j$ is the position within it. According as $s=j-i\bmod3$ is zero, one or two, take
$$
E(i,j,h)=
\begin{cases}
j-h & s=0,\\
h-i & s=1,\\
i-j & s=2.
\end{cases}
$$
Use $(-1)^iE(i,j,h)$ modulo $m$ as the entry. The parents are $(i-1,j,h+1)$ and $(i-1,j+1,h)$ with classes $s+1,s+2$ modulo three. In the three cases their unsigned sum is respectively $h-j,i-h,j-i$. The alternating sign therefore gives the required addition rule.

Interchanging $j,h$ negates the class modulo three and the value of $E$ since $3\mid n-1$. Thus the histogram in each row is invariant under negation and we may ignore the sign in counting. Cyclically rotating the coordinates preserves the class because $h-j\equiv j-i\pmod3$. Within each class this bijection shows that the distribution of the selected difference equals the distribution of $j-h$.

At a row of length $t$ these differences are $1-t,3-t,\ldots,t-1$. Each consecutive block of $m$ terms is uniform because two is invertible. The remainder of length $d=t\bmod m$ gives the same residues as the list for length $d$. The lists for $d$ and $m-d$ concatenate to a full progression, since the next term of the first is $1+d\equiv1-(m-d)\pmod m$. Among $1,\ldots,n$ all nonzero remainders occur equally often under either divisibility condition. Pairing complementary lengths proves balance.

## Attribution and coverage

Balance is automatic for $m=1$. For $m\ge3$ this is a special case of [Hanfeng Lin, electronic supplement, Theorem S1](https://hexagonmath.org/pdf/2612.01894v1#page=66). In the notation of that result the parameter is zero and $2j+h\equiv j-i\pmod3$ on these sides. Both the formula and the symmetry argument overlap. The complementary-list count above gives a short verification of the histogram for this subfamily.

For $m=p^a$ with prime $p\ge5$ and $a\ge1$, admissibility means $n\equiv0,-1\pmod m$. [Chappelon, Theorem 3.4](https://arxiv.org/html/2508.05159v1#S3.Thm4) supplies constructions for multiples of $m$ and for $n\equiv-1\pmod{3m}$. Together with the displayed rule these cover five of the six admissible classes modulo $3m$. The class $m\mid n+1$, $3\mid n$ is outside this combination. That is a restriction on the two constructions, with no claim that those sides are impossible or unclassified by other methods.

Run **node code/triangle-05.cjs**. The checker compares the coordinate formula cell by cell with repeated sums of the top row and tests all residue counts for the 318 pairs in the stated family with odd $1\le m\le55$ and $1\le n\le325$.
