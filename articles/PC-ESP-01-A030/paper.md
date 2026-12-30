# Balanced Steinhaus triangles modulo ten

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A030

There is a balanced Steinhaus triangle modulo ten exactly when $n\equiv0,4,15,19\pmod{20}$. A certificate using twelve progressions of step sixty and one small word proves sufficiency.

A Steinhaus triangle of side $n\ge1$ over $\mathbb Z/m\mathbb Z$ has a top row of $n$ entries. Taking adjacent sums gives each subsequent row, shortening by one each time. Balance means that all $m$ residues occur equally often, so $2m\mid n(n+1)$ is necessary. We call such a side admissible. For the distinction between infinitely many sides and every admissible side see [Chappelon](https://arxiv.org/html/2508.05159v1#S1). All coordinates below start at zero.

[Hanfeng Lin, electronic supplement, Proposition S1](https://hexagonmath.org/pdf/2612.01894v1#page=70) gives complete classifications for moduli six, eight, ten and twelve using periodic words. We give explicit certificates for the indicated modulus here. We do not claim priority for the classification.

Necessity follows by combining $n\equiv0,-1\pmod4$ with $n\equiv0,-1\pmod5$. The later construction uses different boundary data at opposite ends of the top row.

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

## A table of seeds

Use $P=60$, $d=w=5$. The words $s,Q$ have periods dividing sixty and twenty respectively. The numerator degree bound is 192 and the threshold is 14. For each base $b$ listed below, use the record for $n=b+60k$ with $k\ge0$. The three counts shown are the common multiplicities at $k=0,1,2$. The first displayed line is $s$ in six consecutive groups of ten digits. The second gives $(Q,L,R)$. Preserve leading zeros.

**Base 15.** Counts $(12,285,918)$.
$$
\begin{gathered}
\mathtt{2265143076\,9548877656\,9857640938\,7210198021\,9098327106\,4352145433}\\
(\mathtt{55505550555055505550},\ \mathtt{00000},\ \mathtt{00000})
\end{gathered}
$$

**Base 19.** Counts $(19,316,973)$.
$$
\begin{gathered}
\mathtt{9704819870\,3219260310\,9254314825\,3214765360\,4754369875\,8269765810}\\
(\mathtt{55505550555055505550},\ \mathtt{20000},\ \mathtt{80000})
\end{gathered}
$$

**Base 20.** Counts $(21,324,987)$.
$$
\begin{gathered}
\mathtt{6629556399\,0288417785\,1124006399\,0733462285\,1129556844\,0733417780}\\
(\mathtt{50005000500050005000},\ \mathtt{50050},\ \mathtt{00050})
\end{gathered}
$$

**Base 24.** Counts $(30,357,1044)$.
$$
\begin{gathered}
\mathtt{1377576146\,5035997983\,6872571191\,0580947933\,1327021691\,5535492438}\\
(\mathtt{00050005000500050005},\ \mathtt{70550},\ \mathtt{55550})
\end{gathered}
$$

**Base 35.** Counts $(63,456,1209)$.
$$
\begin{gathered}
\mathtt{4439869228\,0560130276\,4489869728\,5060630271\,4434864728\,5560180221}\\
(\mathtt{19141914191419141914},\ \mathtt{05550},\ \mathtt{50550})
\end{gathered}
$$

**Base 39.** Counts $(78,495,1272)$.
$$
\begin{gathered}
\mathtt{9254314825\,3214765360\,4754369875\,8269765810\,9704819870\,3219260310}\\
(\mathtt{55505550555055505550},\ \mathtt{00000},\ \mathtt{00000})
\end{gathered}
$$

**Base 40.** Counts $(82,505,1288)$.
$$
\begin{gathered}
\mathtt{6129551394\,5283417735\,1674056399\,5738962785\,1179501849\,0733917230}\\
(\mathtt{05050505050505050505},\ \mathtt{05500},\ \mathtt{00550})
\end{gathered}
$$

**Base 44.** Counts $(99,546,1353)$.
$$
\begin{gathered}
\mathtt{0649985230\,1522231436\,5699480730\,1072736481\,5694985780\,6572781431}\\
(\mathtt{55505550555055505550},\ \mathtt{10500},\ \mathtt{55000})
\end{gathered}
$$

**Base 55.** Counts $(154,667,1540)$.
$$
\begin{gathered}
\mathtt{9184079018\,5679628578\,9634574063\,5674123528\,4134529013\,0629123078}\\
(\mathtt{93521170399857167534},\ \mathtt{40000},\ \mathtt{60000})
\end{gathered}
$$

**Base 59.** Counts $(177,714,1611)$.
$$
\begin{gathered}
\mathtt{4354529091\,0487989634\,3548213230\,7879826576\,7412132609\,1018565760}\\
(\mathtt{55505550555055505550},\ \mathtt{00000},\ \mathtt{00000})
\end{gathered}
$$

**Base 60.** Counts $(183,726,1629)$.
$$
\begin{gathered}
\mathtt{5289404638\,0376656422\,5289904188\,0876651427\,0284904138\,0326601427}\\
(\mathtt{55555555555555555555},\ \mathtt{00500},\ \mathtt{00050})
\end{gathered}
$$

**Base 64.** Counts $(208,775,1702)$.
$$
\begin{gathered}
\mathtt{5734404633\,5871106422\,5734959688\,0871101972\,0284959633\,5826601972}\\
(\mathtt{00000000000000000000},\ \mathtt{70000},\ \mathtt{40550})
\end{gathered}
$$

## Coverage and verification

The bases are $15,19,20,24,35,39,40,44,55,59,60,64$. They give all admissible residues modulo sixty. The sole earlier positive side missing is four. The top row $\mathtt{1694}$ gives subsequent rows $\mathtt{753}$, $\mathtt{28}$ and $\mathtt{0}$, using each digit exactly once.

Run **node code/triangle-12.cjs**. The program computes the four operator identities by repeated adjacent sums, tests the dimensions and coverage, and checks all counts for the first eight sides in each progression and for the isolated side four. The finite test uses only the first three members of each progression.
