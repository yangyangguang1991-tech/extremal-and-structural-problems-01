# Integer Plotkin bounds for Armstrong codes after fixing columns

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A204

Let $f(q,m+1)$ be the largest number $N$ of columns of a classical Armstrong code. Each column uses at most $q$ symbols, distinct rows agree in at most $m$ positions and each $m$-set is the exact agreement set of a pair. We refine the Plotkin count by balancing integer class sizes after fixing columns. In particular, the upper bounds on $\limsup_{q\to\infty} f(q,m+1)/q$ obtained here are below $3.83828505$ at $m=4$ and below $4.70818760$ at $m=6$.

For the code definition see [Chee, Zhang and Zhang](https://ymchee66.github.io/home/PDF/armstrongjournal.pdf). The computation is a refinement of the classical shortening step in [companion note PC-ESP-01-A203](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A203/paper.md). Nonorthogonality among arbitrary local vectors need not define symbol classes.

## A finite test for each shortening

Fix $0\le a<m<N$ columns, and put $n=N-a$, $M=m-a$. Split the rows into at most $q^a$ classes according to their entries there. Every agreement set containing the fixed columns needs a distinct within-class pair. If $B$ is the largest class size, then $q^a\binom B2\ge\binom nM$. Thus
$$
B\ge B_0=\left\lceil\frac{1+\sqrt{1+8\binom nM/q^a}}2\right\rceil .
$$
Inside this class each remaining column contributes at least $L(B)$ equal pairs, attained by balancing its symbol counts. Transferring a row from a class of size $u$ to one of size $v\le u-2$ decreases the count by $u-v-1$. With $b=B/q$ and $t=\lfloor b\rfloor$ this gives
$$
L(B)=(q-B+qt)\binom t2+(B-qt)\binom{t+1}{2}
=\frac q2 t(2b-t-1).
$$
Each pair agrees at most $M$ more times, so $n L(B)\le M\binom B2$.

The pair density is nondecreasing on integers $B\ge2$. Indeed $L(B+1)-L(B)=t$, and cross multiplication gives
$$
B(B-1)t-2B L(B)=Bt\big(q(t+1)-B-1\big)\ge0 .
$$
Define $\chi_q(b)=t(2b-t-1)/(b(b-1/q))$ on the indicated grid. Since $L(B)/\binom B2=\chi_q(b)/q$, every choice of $a$ gives the necessary condition
$$
\frac nq\chi_q(B_0/q)\le M .
$$
This also covers $B_0\le q$, where the estimate is vacuous.

## Fixed even agreement counts

Let $m=2a+2$ and $M=a+2$ with $a\ge1$ fixed. First, $N/q$ stays bounded. Otherwise take a subsequence tending to infinity. The displayed formula for $B_0$ gives $B_0/q\to\infty$, hence $\chi_q(B_0/q)\to1$, a contradiction. On a subsequence with $N/q\to\alpha>0$ we have
$$
B_0/q\to b_*=\sqrt{2\alpha^M/M!},\qquad
\alpha\chi(b_*)\le M,\qquad
\chi(b)=\frac{\lfloor b\rfloor(2b-\lfloor b\rfloor-1)}{b^2}.
$$
The limiting function is continuous at positive integers and has derivative $2t(t+1-b)/b^3$ on $(t,t+1)$. Thus the left side is strictly increasing once $b_*>1$ and tends to infinity. Its unique equality root bounds every subsequential limit. The integer correction is explicit. Writing $\eta=b-\lfloor b\rfloor$ gives $\chi(b)=1-1/b+\eta(1-\eta)/b^2$.

## Exact brackets

For the two smaller even cases the equality roots lie in the following open intervals.
$$
\begin{array}{ccc|c|cc}
m&a&M&\lfloor b_*\rfloor&\text{left}&\text{right}\\
4&1&3&4&3.83828504&3.83828505\\
6&2&4&6&4.70818759&4.70818760
\end{array}
$$
At either endpoint use the rational $z=2\alpha^M/M!$. Verify $t^2\le z<(t+1)^2$ and determine the sign of
$$
4\alpha^2 t^2 z-(Mz+\alpha t(t+1))^2 .
$$
It is the sign of $\alpha\chi(\sqrt z)-M$ since both sides of the unsquared comparison are positive. It is negative on the left and positive on the right in each row. Run **python shortened-plotkin.py** to check these signs exactly and to test the discrete increment formula on 100,000 integer pairs. The formula for all parameters follows from the algebra above. The brackets locate the upper-bound constants and do not give corresponding lower bounds on the code lengths.
