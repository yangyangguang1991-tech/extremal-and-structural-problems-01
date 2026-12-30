# A degree bound for a cut that is proper on every parent

Yang-Guang Yang  /  Supplement to [PC-ESP-01-A006](README.md)  /  [ORCID](https://orcid.org/0000-0001-9236-7544)

## Purpose

Suppose that a homogeneous equation cuts a chosen projective component properly but vanishes identically on some other components of the same dimension. Replacing that equation by a general one may lose all the designated points on the chosen component. The following construction preserves the equation there, up to multiplication by a power of a linear form. It uses a finite projection and a Jacobian condition on the components where the original equation fails. The degree bound is linear in the degrees of the input equations in fixed ambient dimension.

## Statement

Work over a field $k$ of characteristic zero. All component tests are geometric, after extending to an algebraic closure. Let $X$ be a reduced projective set in $\mathbb P^{d+c}$, of pure dimension $d\ge1$, with $c\ge1$. Let $f$ be homogeneous of positive degree $m$ and assume that $f$ does not vanish identically on at least one component. Call a component exceptional if $f$ vanishes identically on it. Let $Y$ be the reduced union of the exceptional components. We assume the data and this union are defined over $k$. When $Y$ is empty, use $f$ itself.

Choose linear coordinates $(u_0,\ldots,u_d,z_1,\ldots,z_c)$ over $k$ with the following properties.

1. The homogeneous coordinate ring of the affine cone on $X$ is finite over $R=k[u_0,\ldots,u_d]$, and each component dominates the base.

2. There are homogeneous polynomials $F_1,\ldots,F_c$ of positive degrees $b_1,\ldots,b_c$ vanishing on $X$ for which
$$
 J(u,z)=\det\left(\frac{\partial F_i}{\partial z_j}\right)_{1\le i,j\le c}
$$
is nonzero at the generic point of each exceptional component.

**Proposition.** Write $D=\sum_i(b_i-1)$ and $M=\max(m,D)$. There is a homogeneous polynomial $g$ of degree $M$ over $k$ that is nonzero generically on every component. On every nonexceptional component it agrees with $L^{M-m}f$, where $L$ is any fixed linear form vanishing identically on no component. Thus every prescribed zero of $f$ on these components is retained, including points shared with an exceptional component. Additional zeros on $L=0$ are allowed. Every irreducible closed subset of dimension $d-1$ lying in the resulting cut is a component of the full cut.

## Proof

Use a second block of variables $w_1,\ldots,w_c$. Starting at $w$, replace the coordinates one at a time by the coordinates of $z$. Divide the change of $F_i$ at step $j$ by $z_j-w_j$ to obtain a polynomial $B_{ij}(u,z,w)$. Thus
$$
 F_i(u,z)-F_i(u,w)=\sum_j B_{ij}(u,z,w)(z_j-w_j).
$$
The determinant $\Delta=\det B$ is homogeneous of degree $D$. For two distinct solutions of the equations in the same fiber it vanishes since the matrix has the nonzero kernel vector $z-w$. At equal arguments it is $J(u,z)$. This is the standard multivariate Bezoutian construction. For background on the divided-difference determinant see [Brazelton, McKean and Pauli](https://arxiv.org/abs/2103.16614).

Let $K$ be the fraction field of $R$. The generic fiber algebra of the cone on $Y$ is a finite reduced $K$-algebra. In characteristic zero it becomes a product of copies of an algebraic closure of $K$ after scalar extension. Sum over its geometric points, each once, to form
$$
 H(u,z)=\sum_{w\in Y_{\mathrm{gen}}}\Delta(u,z,w).
$$
This is an ordinary polynomial over $k$ in the indicated variables. Indeed each coefficient in $z$ is a trace in the finite generic algebra, hence belongs to $K$. The coordinates $w_j$ are integral over $R$ by finiteness. The coefficient is therefore integral over $R$, and $R$ is integrally closed since it is a polynomial ring. Homogeneity follows because scaling $u$ and $z$ by a nonzero scalar scales the entire set of fiber points by the same scalar. The identity holds at the generic point, and infinitely many scalars are available. Thus $H$ is homogeneous of degree $D$.

Distinct geometric components of the same dimension meet in smaller dimension. By finiteness their intersections cannot dominate the base. In the geometric generic fiber, at a point of a nonexceptional component every summand vanishes. At a point of an exceptional component all summands except the diagonal term vanish. Hence on the former components $H$ vanishes identically, and on the latter it agrees with $J$. Now set
$$
 g=L^{M-m}f+L^{M-D}H.
$$
On each component exactly one summand is generically nonzero. A linear form as required exists because finitely many proper linear subspaces cannot exhaust a vector space over an infinite field. The cut has dimension at most $d-1$ on every component, which proves the last assertion by strict drop of dimension under proper irreducible containment.

## Two planes and the limit of the argument

In projective coordinates $(x,y,z,w)$ take $X=V(xy,z)$ and $f=y$. Set $u=x+y$ and $v=x$, with base coordinates $(u,w)$ and transverse coordinates $(v,z)$. The equation $v^2-uv=0$ proves finiteness. Take $F_1=v(u-v)$ and $F_2=z$. The exceptional branch $y=0$ has $v=u$. Its divided difference gives $H=u-v-u=-v$, hence $g=y-x$. The new intersection has support $V(x,y,z)$ as required. The ideal is $(z,y-x,x^2)$, so the new scheme is nonreduced. Replacing the input equation $xy$ by $(xy)^2$ would already destroy the Jacobian hypothesis, even though the original support would be unchanged.

This last calculation explains a limitation of iteration. The next step would need fresh equations with transverse rank and controlled degree. The construction gives no bound for the heights of coefficients in the trace, no controlled choice of reduced equations after a singular cut, and no proof of a power saving for four exponents and six terms. Its conclusion is a single proper cut under the stated assumptions.

## Reference and terms

Thomas Brazelton, Stephen McKean and Sabrina Pauli, [Bezoutians and the A1-degree](https://arxiv.org/abs/2103.16614). This reference concerns the underlying determinant. The argument above derives the application to components directly. No claim of priority is made.

[The main note](paper.md) gives the counterexample and the dimension criterion. [Terms for reuse](../../RIGHTS.md).
