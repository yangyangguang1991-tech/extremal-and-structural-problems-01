# Sharp integer zero counts for real exponential sums with prescribed signs

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A138

Let $u_m=\sum_{i=1}^n c_i\lambda_i^m$ for $m\in\mathbb Z$, with nonzero real parameters and $0<|\lambda_1|<\cdots<|\lambda_n|$. The characteristic roots are simple, nonzero and nondegenerate. Their powers are linearly independent by the Vandermonde determinant, so the minimal order is $n$. Let $\epsilon,\delta$ denote the signs of the bases and coefficients respectively, and let $V$ count adjacent changes. Products of sign lists are coordinatewise.

**Theorem.** Fix both sign lists and vary the magnitudes. Write $a,b$ for the numbers of distinct even and odd integer zeros. For mixed root signs the attainable pairs are exactly the nonnegative integers satisfying

$$
                      a\le V(\delta),\qquad b\le V(\epsilon\delta).
$$

For constant root sign the exact condition is $a+b\le V(\delta)$. All integer zeros can be positive, as far to the right and as far apart as desired. Each may be required to lie in its own arithmetic progression compatible with the chosen parity, without a prescribed relative order. Roots and coefficients can be real algebraic integers. For constant root sign they can even be ordinary integers, and the individual zero locations can be prescribed in advance.

With coefficient signs free the maxima are $2n-2-V(\epsilon)$ for mixed bases and $n-1$ otherwise. With both lists free and $n\ge2$ the maximum is $2n-3$. The attainable pairs then satisfy precisely $a,b\le n-1$ and $a+b\le2n-3$. For one term there are no zeros.

The [publisher's abstract for Hagedorn](https://mathreports.ca/article/zeros-of-a-real-linear-recurrence-of-degree-ngeq-4/) credits Smiley and Picon for the ternary upper bound, gives the sharp fourth-order result and states the general upper bound $2n-3$. See also [Mohapatra, Bhoi and Panda](https://arxiv.org/pdf/2509.04503#page=2). [Rajaei, Theorem 10](https://arxiv.org/pdf/2612.23443#page=10) gives the unrestricted maximum $2n-3$ in every order $n\ge2$. Here we determine the exact parity counts for each pair of sign patterns, with additional constraints on zero locations. We count distinct indices, with no analytic multiplicities.

## The variation bound

For nonzero real $c_i$ and $s_1<\cdots<s_n$, the function $f(t)=\sum_i c_i e^{s_i t}$ has at most $V(\delta)$ distinct real zeros, where $\delta_i=\operatorname{sgn}(c_i)$ and $V$ counts adjacent sign changes. To prove this divide by the first exponential and call the quotient $h$. Its derivative has the remaining coefficient signs. If $M>0$ zeros are chosen, Rolle's theorem gives $M-1$ derivative zeros between them. If the first two signs agree there is one more to the left. Indeed $h,h'$ have this same sign far to the left whereas the secant slope to the first chosen zero has the opposite sign. Induction proves the bound, starting with one term.

With $\epsilon_i=\operatorname{sgn}(\lambda_i)$ and $s_i=\log|\lambda_i|$, the even indices sample $F$ and odd indices sample $G$, where

$$
             F(t)=\sum_i c_i e^{s_i t},\qquad
             G(t)=\sum_i\epsilon_i c_i e^{s_i t}.
$$

If the roots have one sign, $G=\pm F$ and the total is at most $V(\delta)$. Otherwise the sum of the two bounds is at most $2n-2-V(\epsilon)$. At each change of root sign the two variations together count exactly one. Elsewhere they count zero or two. Alternating coefficient signs attain the larger local value at every position.

## Constant root sign and prescribed locations

Let $r=V(\delta)$ and prescribe any $j\le r$ distinct integer zeros, even allowing nonpositive indices. Add $r-j$ distinct nonintegral half-integers to the list and sort the resulting real nodes $t_1<\cdots<t_r$. Choose any increasing positive integer squares $x_i$ and set $\lambda_i=\epsilon_i x_i$. The evaluation matrix $(x_i^{t_\ell})_{\ell,i}$ is rational and every ordered maximal minor is positive. Indeed each minor is nonzero by the variation bound for $r$ terms. Its sign is constant as the nodes move in the connected ordered region, and at $0,1,\ldots,r-1$ it is a positive Vandermonde determinant.

Divide the coefficients into their $r+1$ maximal blocks of consecutive constant sign. For each choice of one index per block, take on the chosen columns the kernel vector of alternating signed maximal minors, with its first sign chosen to match $\delta$. Extend it by zeros off those columns. The sum over all choices has every required sign, since contributions never cancel and each position occurs. For $r=0$ use the empty determinant one. Clear denominators to obtain integer coefficients. The $r$ distinct nodes exhaust the real zeros of $F$. Since $G=\pm F$, only the prescribed integer nodes are observed. This proves the stronger assertion for a common root sign.

## Independent interpolation for mixed signs

We first select $V(\delta)$ real nodes labeled $F$ and $V(\epsilon\delta)$ labeled $G$, all distinct, at which the corresponding function vanishes. We require that the equations at these fixed nodes have full row rank in the parameters $(c_i,s_i)$. This allows the nodes to move independently later.

Start with two adjacent positions where the root sign changes. Choose increasing slopes and coefficients of modulus one. Exactly one function vanishes at zero and its derivative with respect to either coefficient is nonzero. Grow this interval by adjoining an adjacent position at a time. We give the right extension. For the left extension reverse the list, negate the slopes and replace $t$ by $-t$, then undo the change.

Denote the old functions by $F_0,G_0$ and the old last signs by $\epsilon_*,\delta_*$. Select an invertible square minor in the old parameters $p$, holding all others fixed, and let $p_0$ be the starting value. Let $\epsilon,\delta$ now denote the two new signs. Choose $T$ to the right of every old node, large enough that $F_0(T),G_0(T)$ have signs $\delta_*,\epsilon_*\delta_*$ at $p_0$. For small $\rho>0$ add

$$
        d\,\exp(q(t-T)/\rho)\quad\text{to }F_0,\qquad
        \epsilon d\,\exp(q(t-T)/\rho)\quad\text{to }G_0
$$

with $q$ near one and $d$ of sign $\delta$. The new slope $q/\rho$ is largest, and the change from $(d,q)$ to coefficient and slope is locally invertible for fixed $\rho>0$. At any old node these additions extend smoothly by zero for $\rho\le0$, as exponential decay absorbs every inverse power.

**Both signs retained.** There is no new equation. Fix $q=1$ and $d$ of the chosen sign and use the implicit function theorem on $p$ at $\rho=0$.

**Root sign changed.** Exactly one new equation is required. Fix $q=1$. If the coefficient sign changes impose $F(T)=0$ and start at $d_0=-F_0(T)$. Otherwise impose $G(T)=0$ and start at $d_0=-G_0(T)/\epsilon$. The sign is correct in each case. The enlarged Jacobian in $(p,d)$ is block lower triangular at zero, with last diagonal entry one or $\epsilon$.

**Only the coefficient sign changed.** We need both equations. Increase $T$ if necessary. The difference

$$
 G_0(T)-\epsilon F_0(T)=-2\epsilon\sum_{\epsilon_i=-\epsilon} c_i e^{s_i T}
$$

is nonzero for large $T$ since the old interval contains both signs and the largest slope in the sum is unique. Fix $z=\log(G_0(T)/(\epsilon F_0(T)))\ne0$ at $p_0$. Use the new nodes $T$ for $F$ and $T+\rho z$ for $G$. The new equations take the smooth form

$$
        F_0(T;p)+d=0,\qquad G_0(T+\rho z;p)+\epsilon d e^{qz}=0 .
$$

At $\rho=0$ start at $d_0=-F_0(T)$ and $q=1$. The new block of the Jacobian in $(d,q)$ is

$$
                  \begin{pmatrix}1&0\\ \epsilon e^z&\epsilon d_0 z e^z\end{pmatrix},
$$

which is invertible. The old equations have zero derivatives in the new parameters at zero. This proves the required invertibility in all three cases.

The implicit function theorem now preserves all equations for sufficiently small positive $\rho$ with signs and strict slope ordering unchanged. Choose and fix such a $\rho$. All nodes are distinct and the selected minor remains nonsingular. Even when only one or neither of the two new parameter directions was needed, full row rank holds in the ordinary parameters by the invertible change of coordinates. This completes the induction.

## Selecting exactly the requested zeros

Translate the real nodes to the positive half-line. Translation by $T_0$ replaces $c_i$ by $c_i e^{-s_i T_0}$, an invertible parameter change preserving signs and rank. With the chosen invertible minor, the implicit function theorem now allows independent small perturbations of all node locations while readjusting the parameters.

Select any $a$ of the $F$ nodes and any $b$ of the $G$ nodes. Fix arithmetic progressions of even and odd positive integers respectively for the selected nodes, intersecting the given progressions with the required parity first. For a large integer $L$, replace each selected $t_j$ by $m_j/L$, choosing the closest allowed $m_j$ to $Lt_j$. For every unselected node use $m_j$ of the **opposite** parity to its label. The displacement of every node is $O(1/L)$. The $m_j$ are distinct, arbitrarily large and arbitrarily far apart. Readjust the parameters and put $\lambda_i=\epsilon_i e^{s_i/L}$.

Each of $F,G$ already has its maximum number of distinct real zeros, all listed, and their node lists are disjoint. At the unselected nodes the other function is sampled and is nonzero. No other integer can give a zero. This proves the whole rectangle of attainable counts, including its interior.

To preserve this construction over the real algebraic numbers impose $0<x_1<\cdots<x_n$, the prescribed signs of $c_i$, and all the equations

$$
                   \sum_i c_i x_i^{m_j}\tau_{ij}=0,\qquad
 \tau_{ij}=\begin{cases}1&\text{for an }F\text{ node},\\
                    \epsilon_i&\text{for a }G\text{ node}.\end{cases}
$$

Use both selected and unselected nodes with their original labels. The real solution just constructed has $x_i=e^{s_i/L}$. This finite polynomial system has a real algebraic solution by [transfer for real closed fields](https://rtca2023.github.io/pages_Paris/files_m5/rag-ihp.pdf#page=11). The same exhaustion argument excludes all extra zeros. Multiply the sequence by $DE^m$ for suitable positive integers $D,E$ to clear the algebraic denominators of the coefficients and bases separately. Roots, exponential coefficients, recurrence coefficients and all terms at nonnegative indices are then real algebraic integers. This need not put them in $\mathbb Z$. A terminating construction is to enumerate index lists satisfying the constraints and sample the corresponding semialgebraic sets until one succeeds.

Finally, if neither sign list is fixed, choose two different subsets of the $n-1$ adjacent positions of sizes $a,b$. This is possible under the stated bounds except when $a=b=0$, realized with all parameters positive. Take sign lists $\delta,\eta$ changing at the chosen positions and put $\epsilon=\delta\eta$. Since the two sets differ the root signs are mixed. The rectangle result gives exactly the required pair. Alternating coefficient signs maximize the sum for any fixed mixed root pattern. Taking just one root sign change proves the overall maximum.

## A shorter construction of the unrestricted maximum

For a second way to see attainment put $r=n-1$ and $P(X)=X\prod_{j=1}^{r-1}(X-j/r)$. For large $M$, $MP(e^{-t})$ meets the levels $1,-1$ in at least $2r-1$ distinct positive nodes in total. Each interior simple root gives one nearby point for each level and the endpoint zero gives one from the right in $X$. The function is a sum of $r$ exponentials with nonzero coefficients and slopes $-1,\ldots,-r$.

At the selected nodes the Jacobian in all coefficients and the first $r-1$ slopes is invertible. Its columns up to nonzero factors are $e^{s_i t}$ and, for $i<r$, $t e^{s_i t}$. A nontrivial combination $\sum P_i(t)e^{s_i t}$ with distinct slopes and $\deg P_i<d_i$ has at most $\sum d_i-1$ distinct real zeros. Divide by the first exponential and differentiate $d_1$ times, killing the first polynomial and preserving the other polynomial degrees, then use Rolle's theorem and induction. This proves invertibility.

As before perturb the nodes to $m_j/L$ with $(-1)^{m_j}$ equal to the required level. The adjusted exponential sum sampled at $m/L$ minus $(-1)^m$ now has $2r-1$ zeros. Its positive bases remain distinct and below one, so the last base $-1$ is admissible.

## Reproduction

From the code directory run

```
python -B prescribed-zeros.py
```

For orders one through seven the program tests all 896 combinations of coefficient signs and requested counts in the constant root sign construction. It takes bases $i^2$, evaluates the maximal minors by rational elimination and checks every interpolation equation and sign, then checks the integer zeros up to 30. For example the bases $1,4,9,16,25$ and coefficient list

$$
 (7223810186000,-111489796000,-111489796000,15787870375,-721591664)
$$

give integer zeros exactly at 2 and 4. The remaining real node is $13/2$. The proof of simultaneous interpolation for mixed signs is analytic and does not rely on this test.
