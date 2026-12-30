# A distance argument for the exceptional order 17

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Check the witness](check-order-17.py)

**Proposition.** Every minimizer of the Wiener index among connected simple graphs on 17 vertices of maximum degree at most four is four-regular.

This is the order-17 conclusion of [Tomas Arancibia, Theorem 8](https://doi.org/10.26434/chemrxiv.15013683/v1). The value 247 also appears for order 17 in [Knor, Skrekovski and Tepeh, Table 2](https://match.pmf.kg.ac.rs/electronic_versions/Match81/n1/match81n1_119-132.pdf). We use the regular witness from his Appendix A. The following proof of regularity needs neither an exhaustive search over subdivided graphs nor the precise minimum over regular graphs.

## Proof

The appendix graph has 34 edges and Wiener index 247. Run `python check-order-17.py` to verify its degree sequence, connectivity and index by breadth-first search. Suppose a minimizing graph is not four-regular. Set $s_v=4-d_v$, $S=\sum_v s_v$, $A=\sum_v d_vs_v$ and let $P_3$ count unordered vertex pairs at distance at least three. There are $34-S/2$ edges, so charging distance two first gives
$$
                W\ge 238+S/2+P_3.
$$
The deficit $S$ is positive and even. There are at most
$$
                \sum_v d_v(d_v-1)=204-3S-A
$$
ordered pairs at distance two. Starting with 17 times 16 ordered distinct pairs and removing the $68-S$ adjacent pairs and those at distance two gives $2P_3\ge4S+A$. If $S\ge4$, then $A\ge S$ by connectivity and $W\ge238+3S\ge250$.

It remains to consider $S=2$. Two nonadjacent deficient vertices would permit an extra edge, strictly decreasing the sum while respecting the degree bound. This is the clique observation of [Knor, Skrekovski and Tepeh, Proposition 6](https://match.pmf.kg.ac.rs/electronic_versions/Match81/n1/match81n1_119-132.pdf).

If two vertices have degree three, they must therefore be adjacent. Each reaches at most three other vertices at distance one and at most $2+3+3=8$ at distance two. Each has at least five far partners. The two lists of unordered pairs are disjoint since the two deficient vertices are adjacent. Thus $P_3\ge10$ and $W\ge249$.

If one vertex has degree two, it has at least $16-2-6=8$ far partners. Each of its two neighbors has degree four and reaches at most $1+3+3+3=10$ vertices at distance two. Each has at least two far partners. The three lists of unordered pairs are disjoint because the three starting vertices are mutually within distance two. Hence $P_3\ge12$ and $W\ge251$.

All possibilities contradict minimality in the presence of the regular witness. This proves the proposition.

## Scope

The argument uses the edge-addition step only for a minimizer. It does not rederive the lower bound 248 for every nonregular graph in Proposition 7 of the preprint. It does not establish that the value 247 is the minimum over regular graphs. Those stronger assertions are unnecessary for the regularity conclusion.
