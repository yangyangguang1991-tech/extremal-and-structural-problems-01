# Signed multiplicities and the scope of the prior result

[Manuscript](paper.md) · [Rees and Smyth, chapter record](https://doi.org/10.1007/BFb0084888) · [Chapter preview](https://page-one.springer.com/pdf/preview/10.1007/BFb0084888) · [Coppersmith, Mossinghoff, Scheinerman and VanderKam, pp. 4–5](https://arxiv.org/pdf/2304.11254#page=5) · [Mossinghoff, p. 4](https://arxiv.org/pdf/2612.08505#page=4)

The primary chapter is Elmer Rees and Christopher Smyth, *On the constant in the Tarry–Escott problem*, Lecture Notes in Mathematics 1415, pp. 196–208. The record and opening preview do not give a complete text for the relevant proof. Use Proposition 2.1(iii) and Lemma 2.1 in the accessible paper by Coppersmith and coauthors for the precise statements. They attribute the method to Rees and Smyth. Their upper endpoint $n+2+(n-3)/6=(7n+9)/6$ is strict. Replacing it by an inclusive inequality without argument would change an integer case.

## Direct verification of the input

Take monic split polynomials $F,G$ of equal degree $0<n<p$ over the prime field, with $F-G=C\ne0$. The root sets are disjoint and $F'=G'$. A signed multiplicity $m_a$ is the ordinary integer difference of orders at $a$. In rational functions,
$$
 -(X^p-X)(F'/F-G'/G)=C(X^p-X)F'/(FG).
$$
Every possible pole of the logarithmic derivative difference is simple. At a field element the first factor on the left has a simple zero with derivative one. The product is therefore a polynomial h taking the residue $m_a$ at a. Since the leading coefficient n of $F'$ is nonzero modulo p, the degree is exactly $p-n-1$. The multiplicities of each split degree-n polynomial sum to n, so the ordinary signed total is zero and the absolute total is $2n$. Passing to centered representatives cannot increase the absolute total, hence the recorded upper bound $2n$. The two versions of the absolute sum are different assertions. When $p\ge n+2$, h is nonconstant and each specified value has at most $p-n-1$ preimages.

This derivation makes the input checkable independently of access to the chapter. It does not establish priority for later extensions. The inaccessible parts of the chapter could contain further comparisons. The integer parameter counts in the programs do not count new prime discoveries or integral solutions.
