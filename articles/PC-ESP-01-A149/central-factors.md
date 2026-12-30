# Two exterior factors at a central terminal

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article A149](paper.md)  /  [Check](central-factors.py)  /  [Output](central-factors.txt)

Consider a centered pair of size six over the 5-adic integers. Put

$$
P(Y)=Y(Y-1)(Y-4),\qquad F(X)=P(X^2),\qquad G(X)=P(X^2)-100.
$$

The polynomial $P(Y)-100$ has three simple roots congruent to $0,1,4$ modulo five. Write them as $25s,b,c$ in this order. The root near zero has this form because

$$
s(25s-1)(25s-4)=4
$$

has a unique solution near one by the simple-root form of Hensel's lemma. The units $s,b,c$ are squares since they reduce to nonzero squares modulo five. Thus both degree-six polynomials split with the required reflection, and $F-G=100$.

At $X=5z$, remove the factor $25$ from each polynomial. The central factors are $f(z)=z^2$ and $g(z)=z^2-s$. The exterior values are $U(0)=4$ and $V(0)=bc$. Evaluating at zero gives

$$
U(0)f(0)-V(0)g(0)-4=bcs-4=0.
$$

Replacing both exterior values by $U(0)$ would give $4s-4$. Its valuation is exactly three since

$$
4(s-1)=125s^2(1-5s).
$$

The two exterior values agree modulo five, as required for the linear correction. The exact equations in the article keep both of them.

Run **python -B central-factors.py** in this directory. The script lifts the three roots and their square roots separately, multiplies all six linear factors and checks both residuals at 61 precisions. The argument above gives the identity at every precision.
