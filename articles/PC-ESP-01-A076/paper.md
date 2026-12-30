# Regularity of Wiener minimizers among chemical graphs at 27 orders

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A076

**Theorem.** Let $G$ minimize the sum $W$ of distances over unordered vertex pairs among connected simple graphs of order $n$ and maximum degree at most four. If $43\le n\le45$ or $69\le n\le92$, then $G$ is four-regular. At $n=80$ the minimum is $9760$.

## Counting short walks

Write $d_v$ for the degree of $v$, put $s_v=4-d_v$ and use both orientations of each edge in the last sum below.
$$
S=\sum_v s_v,\qquad A=\sum_v d_vs_v,\qquad B=\sum_{(u,v)}s_us_v .
$$
The numbers of directed nonbacktracking walks of lengths one to three are
$$
N_1=4n-S,\qquad N_2=12n-3S-A,\qquad N_3=36n-9S-6A+B .
$$
Indeed, sum $d_v(d_v-1)$ at the middle vertex for length two. For length three sum $(3-s_u)(3-s_v)$ over oriented middle edges. Each ordered pair at distance $j$ contributes at least one walk to $N_j$. Let $P_j$ count unordered pairs at distance at least $j$. Charging three or four per ordered pair, deducting the short-distance savings and keeping one unit for each longer distance gives
$$
\begin{aligned} 2W&\ge 3n(n-1)-2N_1-N_2+2P_4,\\ 2W&\ge 4n(n-1)-3N_1-2N_2-N_3+2P_5. \end{aligned}
$$
With $L_3=n(3n-23)/2$ and $L_4=2n(n-19)$, these become
$$
W-L_3\ge (5S+A)/2+P_4,\qquad W-L_4\ge (18S+8A-B)/2+P_5 .
$$

## Excluding degree defects

Suppose the minimizer has a degree defect. Then $S=4n-2|E(G)|$ is positive and even. Connectivity gives $A\ge S$ and $B\le3A$. If $S\ge4$, the two algebraic penalties are at least $12$ and $46$. If $S=2$, a single bivalent vertex gives $(A,B)=(4,0)$, while two trivalent vertices give $A=6$ and $B\le2$.

For the first bound, any vertex of degree at most two has at most $1+2+6+18=27$ vertices within distance three, including itself. Otherwise all deficient vertices are trivalent and at least two exist. They are pairwise adjacent by [Knor, Skrekovski and Tepeh, Proposition 6](https://match.pmf.kg.ac.rs/electronic_versions/Match81/n1/match81n1_119-132.pdf). Indeed, adding a missing edge between them would strictly reduce $W$. Each of two such vertices has at most $2+3+3=8$ second neighbors, so its radius-three ball has size at most $1+3+8+24=36$. Their lists of distant pairs are disjoint since the two centers are adjacent. Writing $x_+=\max(0,x)$, we obtain
$$
W-L_3\ge T_3=\min\{7+(n-27)_+,\,8+2(n-36)_+\}.
$$

For the second bound, only a single bivalent vertex can give an algebraic penalty below $41$. Its penalty is $34$ and its radius-four ball has size at most $27+54=81$. Thus
$$
W-L_4\ge T_4=\min\{41,34+(n-81)_+\}.
$$

## Regular witnesses

Use $L_3$ for the first three orders. The following distance counts $h_j$ are for unordered pairs. The diameter in each row is four.
$$
\begin{array}{c|rrrr|r|rr} n&h_1&h_2&h_3&h_4&W&W-L_3&T_3\\\hline 43&86&258&542&17&2296&17&22\\ 44&88&264&573&21&2419&21&24\\ 45&90&270&607&23&2543&23&25 \end{array}
$$
Use $L_4$ for the other orders. The certified excesses are
$$
\begin{array}{c|rrrrrrrr} n&69&70&71&72&73&74&75&76\\ W-L_4&32&33&32&32&28&28&29&29\\\hline n&77&78&79&80&81&82&83&84\\ W-L_4&24&30&32&0&21&29&24&24\\\hline n&85&86&87&88&89&90&91&92\\ W-L_4&21&24&28&36&40&40&39&39 \end{array}
$$

Every witness has excess strictly below the corresponding threshold. A minimizer with a defect would therefore have larger index than a feasible graph. This proves regularity. At order $80$ the second walk inequality gives $W\ge L_4$ for every feasible graph, and the witness attains $L_4=9760$. The other rows establish upper bounds on the minimum.

## Reproducing the certificates

Run **python -B local-tests.py** in the article directory. The checker contains explicit edge pairs on labels $0,\ldots,n-1$ at orders $43$ to $45$, $69$ to $72$ and $89$ to $92$. These graphs were found by switching edges. The proof uses only the resulting finite lists.

For orders $73$ to $88$ start from the incidence graph of the symplectic generalized quadrangle over $\mathbb F_3$. Order the nonzero vectors of $\mathbb F_3^4$ with first nonzero entry one lexicographically. Use the form
$$
\langle(a,b,c,d),(e,f,g,h)\rangle=af-be+ch-dg .
$$
Two distinct orthogonal points span a totally isotropic plane equal to its orthogonal complement. Its four projective points form a line. Enumerate the mutually orthogonal four-subsets in lexicographic order. Number the forty points from zero and the forty lines from forty. Join each point to its lines. The checker reads the edge changes in **code/04.cjs** for this range only. Each record gives the order, parent, deleted vertices, further edge deletions, insertions and target histogram. Surviving labels are retained.

The checker tests simplicity and all degrees, computes shortest paths by the Floyd-Warshall algorithm, rejects disconnection and compares every distance count. It evaluates $W=\sum_j jh_j$ and both sides of each required strict comparison with integers.

## Related work

The question is [Knor, Skrekovski and Tepeh, Conjecture 2.2](https://dirros.openscience.si/Dokument.php?id=29457&lang=slv#page=3). [Arancibia, Theorems 5 and 8](https://doi.org/10.26434/chemrxiv.15013683/v1) compares distance penalties with explicit regular graphs and proves regularity through order 42. See also [Prizmic, Section 6](https://arxiv.org/abs/2612.04745). Here the disjoint lists of distant pairs and the third walk count give complementary tests. The ranges leave orders 46 to 68 and orders above 92 outside this argument.
