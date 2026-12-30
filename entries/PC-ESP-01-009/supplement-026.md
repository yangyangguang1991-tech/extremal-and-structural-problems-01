# Four obstructions to balanced Steinhaus triangles

## The question and the answer

Over the cyclic group of order $m$, a word of length $n$ generates a triangle by successively adding adjacent entries. A balanced triangle contains each residue the same number of times. Divisibility of $n(n+1)$ by $2m$ is necessary. It is not sufficient. [Hanfeng Lin, Proposition S3 and Table S3](https://hexagonmath.org/pdf/2612.01894v1#page=74) lists two counterexamples. We supply a separate implementation of the finite exclusion and spell out its invariant. For the attribution, see [Jonathan Chappelon, Balanced simplices, Section 1.1](https://arxiv.org/pdf/1402.4912#page=2) and [its reference 8](https://arxiv.org/pdf/1402.4912#page=33). Chappelon attributes the cases $(15,5)$ and $(21,6)$ to his doctoral thesis. [Lin's introduction](https://hexagonmath.org/pdf/2612.01894v1#page=2) records the same attribution. We follow [Lin, Theorem 8 and Table 1](https://hexagonmath.org/pdf/2612.01894v1#page=53) for $(14,7)$ and $(18,8)$.

## A complete finite test

Let $a_0,\ldots,a_{l-1}$ be a prefix. Append a letter $t$ in position $l$. The old triangle remains unchanged on its left. The new cells are exactly the following rightmost entries at depths $j=0,\ldots,l$,

$$
 t+\sum_{s=1}^j \binom js a_{l-s}\pmod m.
$$

Indeed the cell at depth $j$ above an interval of length $j+1$ has the binomial coefficients as its weights, by Pascal's identity. This includes depth zero. Let $b=n(n+1)/(2m)$ and keep a histogram for the entire prefix triangle. Start at the empty word. Try every $t$ in $0,\ldots,m-1$, adding the full column with multiplicities. Recurse precisely if every updated count is at most $b$, then undo the entire column.

Every rejected prefix violates the quota permanently. Each retained word has a unique parent, and all possible next letters are tested. At length $n$ the counts sum to $mb$, so the upper bounds force equality in all bins. The test therefore counts every balanced word once. The independent run gives these populations by length starting at zero.

$$
 \begin{array}{c|c|c|rrrrrrrr}
 m&n&b&0&1&2&3&4&5&6&7\\ \hline
 14&7&2&1&14&195&2556&25050&106326&46692&0\\
 15&5&1&1&15&182&1152&552&0&-&-
 \end{array}
$$

The two target lengths have populations zero although their total sizes are $28=2\cdot14$ and $15=1\cdot15$. Either case alone disproves the universal assertion.

## What follows for the constructions

Lin also reports a classification for cyclic groups when $\min(m,n)\le15$ and an eventual existence theorem for fixed finite abelian groups. The two finite counts alone establish neither of those stronger statements. They settle the universal yes-or-no question. The small-modulus constructions in this volume can be used for their explicit words or periodicity properties. Lin's classification covers their small moduli. Here the explicit constructions are of separate interest.

## An independent recurrence and two further cases

The following second enumeration stores only the right edge and the histogram. Write $r_j$ for the last entry at depth $j$ of the existing triangle. After appending $t$, set $s_0=t$ and $s_{j+1}=r_j+s_j$ modulo $m$. At each depth the last two entries are the old final entry and the new one, so the recurrence follows from the adjacent-sum rule itself. It does not use the binomial formula.

Increase the histogram one cell at a time. If a bin is full before its next insertion, every completion exceeds the quota in that bin. Undo only the insertions already made on that branch. By induction on depth, this restores the parent histogram exactly and counts each surviving prefix once. At full depth the quota test implies balance because the quotas sum to the number of cells. The counters are exact since every level has at most $m^n$ words and $18^8<2^{53}$, with the same bound for the other three pairs.

For $(21,6)$ the successive populations, including the empty word, are
$$
 1,\ 21,\ 380,\ 4536,\ 14628,\ 2856,\ 0.
$$
For $(18,8)$ they are
$$
 1,\ 18,\ 323,\ 5590,\ 81016,\ 718548,\ 1917300,\ 316584,\ 0.
$$
The counts for $(14,7)$ and $(15,5)$ agree at every depth with the table above. Chappelon records the exclusion at $(21,6)$. The case $(18,8)$ appears in Lin's Theorem 8 and Table 1. These four finite computations do not give a classification for arbitrary moduli.

Run **node column-counts.cjs** from this directory with Node.js 18 or later. The first two fields are the modulus and side length. The other fields give the populations in order of increasing depth. See the [program](column-counts.cjs) and the [output](column-counts.txt).
