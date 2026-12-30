# Admissible side lengths of balanced Steinhaus triangles modulo six

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A026

A balanced triangle modulo six exists exactly when $12\mid n(n+1)$. We verify this classification with three infinite top rows. Within each residue class the finite top rows are nested prefixes.

A Steinhaus triangle of side $n\ge1$ over $\mathbb Z/m\mathbb Z$ has a top row of $n$ entries. Taking adjacent sums gives each subsequent row, shortening by one each time. Balance means that all $m$ residues occur equally often, so $2m\mid n(n+1)$ is necessary. We call such a side admissible. For the distinction between infinitely many sides and every admissible side see [Chappelon](https://arxiv.org/html/2508.05159v1#S1). All coordinates below start at zero.

## Comparison with the literature

The modulus-six question appears in [Chappelon and Eliahou](https://arxiv.org/pdf/1102.2065#page=13). [Hanfeng Lin, electronic supplement, Theorem S5 and Table S7](https://hexagonmath.org/pdf/2612.01894v1#page=82) gives the same coverage by three words. There is also overlap at the level of the actual words. The first sequence below is the termwise negative of word A modulo six. The second equals word B term for term. Separating its first four symbols merely rotates the period shown after them. The third is word C. Negation commutes with taking adjacent sums and permutes the histogram. The contribution here is an explicit verification with a two-direction difference identity and a short runnable certificate. No novelty is claimed for the existence statement or the words.

## A certificate with three infinite rows

Write $D$ for the adjacent-sum operation on infinite words. A string in parentheses is repeated indefinitely. Select the top row by taking the first $n$ symbols of $x$. The simultaneous conditions modulo three and four give exactly the four classes shown.
$$
\begin{array}{c|l|l}
n\bmod12& x&\text{first 16 entries of }D^4x,\ D^{16}x\\
0,8&\mathtt{4553(311250)}&\mathtt{3243210540210540}\\
3&\mathtt{2342(045012042342)}&\mathtt{4534501231204534}\\
11&\mathtt{0412(155442152445)}&\mathtt{1540510540543513}
\end{array}
$$
Every row has horizontal period twelve from position four. Thus the sixteen equal entries for the two indicated rows prove equality everywhere. Iterating $D$ gives vertical period twelve from row four. In the square $4\le i,j\le15$ the count of each residue is 24 for each word.

## Two finite differences

Fix a residue and let $F(i,j)$ indicate its occurrence at position $j$ of $D^ix$. Extend by zero at negative indices. Put $H(n)=\sum_{i,j\ge0,\,i+j<n} F(i,j)$ and form
$$
G(i,j)=F(i,j)-F(i-12,j)-F(i,j-12)+F(i-12,j-12).
$$
The two periods force $G$ to vanish outside $[0,15]^2$. For $n\ge7$ this square lies inside $i+j<n+24$. Summing there, translating the indices and then telescoping on the square gives
$$
H(n+24)-2H(n+12)+H(n)=\sum_{i,j=4}^{15} F(i,j)=24.
$$
The target $n(n+1)/12$ has the same second difference. The following pairs list the initial side and count for each residue, checked by direct iteration.
$$
\begin{array}{c|l}
0&(12,13),\ (24,50)\\
8&(8,6),\ (20,35)\\
3&(3,1),\ (15,20),\ (27,63)\\
11&(11,11),\ (23,46)
\end{array}
$$
For each class the two smallest eligible sides at least seven now propagate indefinitely. The extra case at three completes the proof.

Run **node code/triangle-02.cjs** to reconstruct the horizontal prefixes, the square histograms and the initial counts. It also checks every admissible length through 360. Only the recurrence extends the finite computation to arbitrary lengths.
