# Three more parameter regions for majorization in tripartite systems

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A098

For every three-site input in local dimension $d\ge2$ we prove the output comparison in the interval
$$
 \frac{4d}{4d+7}\le p\le\frac{d^2}{d^2-1}.
$$
Two input conditions give the entire parameter range. They concern total marginal purity and maximum product overlap. The interval follows from a dimension-independent estimate of the excess trace of a sum of marginals. The proof below includes the preliminary comparisons of [companion note PC-ESP-01-A097](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A097/paper.md), so no argument from another file is required.

## Formulation and background

Write $\mathcal D_{p,d}(X)=(1-p)X+(p/d)\operatorname{Tr}(X)I$ for $d\ge2$ and $0\le p\le d^2/(d^2-1)$. For the state $\rho$ of $n$ sites let $X=\mathcal D_{p,d}^{\otimes n}(\rho)$ and let a star denote the same construction for $|0^n\rangle\langle0^n|$. The question of [Song, Wang, Tomamichel and Fang, equations (1) and (2)](https://arxiv.org/pdf/2609.37240#page=2) asks whether $\lambda(X)\prec\lambda(X_*)$. Their approximate comparison and exact shifted log-determinant inequality concern different tests. [Song and Chen, Proposition 3](https://arxiv.org/pdf/2603.25410#page=3) prove weighted two-body alignment for marginals of a common three-qubit state. Their counterexample allows incompatible states. [Eriksson, Sections 3 and 4](https://airr.science/papers/ARR-2026-154SP63TGV9F7VES/) also reports the full two-copy and three-qubit channel comparisons. We assign no priority to those cases.

For Hermitian $A$, write $K_k(A)$ for the sum of its $k$ largest eigenvalues and $T(A)=\operatorname{Tr}A_+$. Diagonalization gives
$$
 K_k(A)=\max_{\operatorname{rank}Q=k}\operatorname{Tr}(QA),\qquad
 T(A)=\max_Q\operatorname{Tr}(QA)
$$
over orthogonal projections. Both functions are convex and subadditive. In particular it suffices to prove the channel assertion for pure inputs. At equal trace, majorization means $K_k(X)\le K_k(X_*)$ for all $k$. It suffices to check $T(X-uI)\le T(X_*-uI)$ at each distinct eigenvalue $u$ of $X_*$. Choose $u=\lambda_k(X_*)$ in $K_k(X)\le ku+T(X-uI)$. A common real affine transformation preserves majorization, since sums at the bottom follow by subtraction from the trace.

On two copies write $F_i$ for the swap at site $i$. These involutions commute. Define the positive linear compression $C$ by $\operatorname{Tr}(Q C(Z))=\operatorname{Tr}((\rho\otimes Q)Z)$. Positivity follows by testing positive $Q$. The swap trace identity gives $C(\prod_{i\in J}F_i)=\rho_J\otimes I_{J^c}$. We suppress the extra identities in sums of marginals. Purities and largest local eigenvalues refer to the original reduced states.

## Three sites and the breakpoints

For $p>0$ set $q=p/d$, $b=(1-p)/q$ and
$$
 S=\sum_i\rho_i,\quad M=\sum_i\rho_{\widehat i},\quad
 Y=S+bM+b^2\rho,\quad X=q^3(I+bY).
$$
Here $\widehat i$ omits site $i$. The four levels of $Y_*$, in order of increasing count $m$ of zero coordinates, are $0,1,2+b,3+3b+b^2$, with multiplicities $\binom3m(d-1)^{3-m}$. They are increasing for $b\ge-1/d$. The identity channel $p=0$ needs no calculation.

First let $b\ge0$. The spectrum of $S$ is majorized by that of $S_*$, by taking independent pure decompositions of the three one-site marginals. All pure local choices give the same spectrum. Positivity handles the breakpoint zero. At one we have
$$
 T(Y-I)\le T(S-I)+b\operatorname{Tr}M+b^2
 \le 3d-1+3db+b^2=T(Y_*-I).
$$
Also $\|Y\|\le3+3b+b^2$. Thus for every $b\ge0$ the first prefix and all prefixes with $k\ge3d-2$ are settled. A sufficient condition for the remaining prefixes is $T(M-I)\le2$. Indeed $M\ge0$ and $\operatorname{Tr}M=3d$ then give $K_k(M)\le\min(k+2,3d)=K_k(M_*)$. The reference terms $S_*,M_*,\rho_*$ are simultaneously ordered by $m$, so their Ky Fan sums add with nonnegative coefficients.

Let $W_j$ be the compression of the projection onto the sectors with exactly $j$ negative swaps. They sum to $I$. On each sector the sums of single swaps, pair products and the triple product have values $3-2j,3-2j(3-j),(-1)^j$. Consequently
$$
 (2+b)I+(1+b)^2\rho-Y=4(1+b)W_2+4(1-b)W_3.
$$
For $0\le b\le1$ this gives $T(Y-(2+b)I)\le(1+b)^2$, precisely the missing comparison.

## Negative contraction

Set $b=-c$, $0<c\le1/d$. For every bipartite state $\tau$ with second dimension $d$, $\tau\le d\,\tau_1\otimes I$. For a pure state this is Cauchy-Schwarz applied to its at most $d$ Schmidt terms, and mixing preserves the inequality. Summing cyclically yields $M\le d S$, hence $Y\ge0$. The swap formula gives $Y\le(2-c)I+(1-c)^2\rho$, settling the two upper breakpoints. Also $I-S+M-\rho=8W_3\ge0$, so
$$
 Y-I\le(1-c)(S-I-c\rho).
$$
For $d\ge3$ we prove $T(S-I-c\rho)\le3d-1-c$. Multiplication by $1-c$ then gives precisely $T(Y_*-I)$.

Take $\rho=|\psi\rangle\langle\psi|$. Order the three one-site spectra $x_i,y_j,z_l$ decreasingly from index zero. Relabel sites so that $A=1-x_0\ge E=1-y_0\ge C_0=1-z_0$ and write $D=A+E+C_0$. The joint probability of the two leading local vectors at sites two and three is at least $1-E-C_0$ and at most $\|\rho_{23}\|=x_0$. Thus $A\le E+C_0$ and $D\le4E$.

For $x,y,z\in[0,1]$,
$$
 xy+yz+zx-xyz-(x+y+z-1)_+\ge(1-z)\min(xy,(1-x)(1-y)).
$$
Above the threshold the left side equals $(1-x)(1-y)(1-z)$, and below it the bound follows by dropping $z(x+y)$. For $j\ne0$ we have $y_j\le E\le A$, hence $x_i+y_j\le1$. Summing over all triples and retaining only these $j$ on the right gives
$$
 T(S-I)\le3d-1-(d-1)E.
$$
This suffices if $(d-1)E\ge c$. Otherwise $D\le4c/(d-1)\le2/3$. The leading product vector $v$ has eigenvalue $H=2-D\ge4/3$ in $S-I$, and $|\langle v,\psi\rangle|^2\ge1-D$ by the union bound. For a projection $Q$ put $h=1-\langle v,Qv\rangle$. The trace against $Q$ loses at least $Hh$ from the positive part. Resolving $\psi$ along $v$ and its orthogonal complement gives $\|(I-Q)\psi\|\le\sqrt h+\sqrt D$. Therefore
$$
\begin{aligned}
 \operatorname{Tr}Q(S-I-c\rho)-(3d-1-c)
 &\le c(\sqrt h+\sqrt D)^2-Hh-(d-1)E\\
 &\le cDH/(H-c)-(d-1)E\le(16/9-2)E.
\end{aligned}
$$
The last line completes the square and uses $H/(H-c)\le4/3$ and $c\le1/3$. Maximizing proves the claim.

For $d=2$ and $p=1+t$, the map $R(A)=\operatorname{Tr}(A)I-A=\sigma_y A^{\mathsf T}\sigma_y$ satisfies $\mathcal D_{1+t,2}=R\circ\mathcal D_{1-t,2}$. Acting on all sites gives a global transpose followed by unitary conjugation. Thus the positive-contraction qubit result, from Song and Chen and the common ordering above, covers this case too. See also [Song and coauthors, equation (114)](https://arxiv.org/pdf/2609.37240#page=18) for the general transpose-reduction identity.

## A trace estimate uniform in dimension

In this section $\rho=|\psi\rangle\langle\psi|$. Write $\ell_i=\|\rho_i\|$, $a_i=1-\ell_i$, $D=\sum a_i$ and $L=3-\sum\operatorname{Tr}\rho_i^2$. We will show
$$
 T(M-I)\le 2+\tfrac43 L. \tag{1}
$$
The loss relative to the product case is proportional to the sum of local linear entropies. We use three local eigenbases ordered from index zero. Write $\lambda_{ix}$ for the eigenvalues, $b_{ix}=1-\lambda_{ix}$, $\phi_{ix}=\langle x_i|\psi\rangle$ for the unnormalized opposite slices, and define the column maps
$$
 V_{ix} z=z_i\otimes\phi_{ix},\qquad V_i=[V_{ix}]_x,\qquad V=[V_1,V_2,V_3].
$$
All tensor products are placed in site order. Then $VV^*=M$ and $V_i^*V_i$ is block diagonal with entries $\lambda_{ix}I$, since the slices are orthogonal. Put $G=V^*V-I$. Its positive trace is $T(M-I)$ by equality of the nonzero squared singular values.

### Three leading slices

Keep only the off-diagonal blocks $V_{i0}^*V_{j0}$, $i\ne j$, of $G$ in a matrix $H$, setting all other blocks to zero. Let $P_m$ be the probability of exactly $m$ nonzero coordinates of $\psi$ in these bases. Let $w_i$ be the vector on site $i$ obtained by fixing both other coordinates to zero. For each pair $i,j$, contraction at the remaining site $k$ gives a term $w_iw_j^*$ from its zero coordinate. The Hermitian matrix formed by these terms has at most one positive eigenvalue, as it is a rank-one matrix minus its diagonal blocks. Its quadratic form on $z=(z_i)$ is
$$
 \left|\sum_i w_i^*z_i\right|^2-\sum_i|w_i^*z_i|^2
 \le\tfrac23\left(\sum_i\|w_i\|^2\right)\|z\|^2.
$$
Here $\sum_i\|w_i\|^2=3P_0+P_1$. Each remaining pair of adjoint blocks contributes positive trace equal to the trace norm of one block. It factors through the nonzero coordinates of $k$. The trace norm is at most the product of the Hilbert-Schmidt norms of the two coefficient arrays, hence at most
$$
 \tfrac12\big(\Pr[J_i=0,J_k\ne0]+\Pr[J_j=0,J_k\ne0]\big),
$$
where $J$ denotes the basis outcome. Summing over the three pairs counts a string of weight $m$ with factor $m(3-m)/2$. Subadditivity gives
$$
 T(H)\le 2P_0+\tfrac23 P_1+P_1+P_2
 =2-P_1/3-P_2-2P_3\le2-D/3. \tag{2}
$$

### Charging the remaining blocks

Put $B_i=\operatorname{diag}_x(b_{ix}I)$. For an orthogonal projection $Q$ on the column space set $t_i=\operatorname{Tr}(B_i Q_{ii}^2)$, where $Q_{ii}$ is the whole site block. Then
$$
 \operatorname{Tr}(B_iQ_{ii})=t_i+
 \sum_{j\ne i,x,y} b_{ix}\|Q_{ix,jy}\|_2^2
$$
by $Q^2=Q$. Here $\|\cdot\|_2$ is the Hilbert-Schmidt norm. For each unordered pair,
$$
 \sum_{x,y}\sqrt{b_{ix}b_{jy}}\,\|Q_{ix,jy}\|_2^2
 \le\sqrt{t_i t_j}\le(t_i+t_j)/2.
$$
Indeed write $Q=UU^*$ with $U$ an isometry. The left side is the trace product of $U_i^*\sqrt{B_i}U_i$ and $U_j^*\sqrt{B_j}U_j$. The squared norm of the first is $\operatorname{Tr}(\sqrt{B_i}Q_{ii}\sqrt{B_i}Q_{ii})\le t_i$, by the arithmetic-geometric mean on each pair of diagonal weights. The other norm has the same bound at $j$. Summing uses each $t_i$ exactly once. Thus after separating $H$, every remaining off-diagonal pair has quadratic penalty at least
$$
 h_{ix,jy}=b_{ix}+b_{jy}+\sqrt{b_{ix}b_{jy}}.
$$
Each pair with $(x,y)\ne(0,0)$ has positive penalty. Completing the square in $\|Q_{ix,jy}\|_2$ bounds its contribution by $\|V_{ix}^*V_{jy}\|_2^2/h_{ix,jy}$.

Bound this sum by allowing both orientations when both indices are nonzero. In the orientation $y\ne0$ we have $b_{jy}\ge\max(1/2,1-a_j)$. The leading eigenvalue deficits satisfy $a_j\le a_i+a_k$ by the two-vector union bound and the opposite Schmidt spectrum. It follows that
$$
 h_{ix,jy}\ge a_i+1-a_j+\sqrt{a_i/2}\ge\ell_k+\sqrt{a_i/2}.
$$
Tracing over $i,j$ in the product of the lifted marginals gives
$$
 \sum_x\sum_{y\ne0}\|V_{ix}^*V_{jy}\|_2^2
 =\operatorname{Tr}\left[\rho_k\operatorname{Tr}_i
       \left(\sum_{y\ne0}|\phi_{jy}\rangle\langle\phi_{jy}|\right)\right]
 \le\ell_k a_j,
$$
with $x$ unrestricted. Hence this orientation costs at most $a_j[1-f(a_i)]$, with $f(t)=\sqrt{t/2}/(1+\sqrt{t/2})$, using $\ell_k\le1$. For fixed $j$, monotonicity and concavity with $f(0)=0$ give $f(a_i)+f(a_k)\ge f(a_i+a_k)\ge f(D/2)$, since $2a_j\le D$. Taking the maximum over $Q$ and using (2) yields
$$
 T(M-I)\le 2+D\left(\tfrac53-\frac{\sqrt D}{2+\sqrt D}\right).
$$
Always $L\ge D$. If $D\ge1$ this proves (1). For $D\le1$, the fraction is at least $D/3$. Also $\operatorname{Tr}\rho_i^2\le(1-a_i)^2+a_i^2$ and $a_i\le D/2$, so $L\ge2D-D^2$. Now $D(5-D)\le4D(2-D)$, proving (1) throughout.

## An interval independent of local dimension in the rescaled parameter

Put $u=\operatorname{Tr}Q\rho$, $v=1-u$ and $w_j=\operatorname{Tr}QW_j$ for a projection on the physical space. The vector $\psi\otimes\psi$ has even global swap parity. The mean number of negative local swaps is $L/2$, hence $\langle\psi,W_2\psi\rangle=L/4$. Since $W_2\le W_0+W_2=(I+\rho)/2$, the triangle inequality applied to $W_2^{1/2}\psi$ gives
$$
 \sqrt L/2\le\sqrt{u w_2}+\sqrt{v(1+v)/2}.
$$
The first term uses the trace of $QW_2Q$ to bound its norm. The second uses $|\langle\psi,(I-Q)\psi\rangle|=v$. By Cauchy-Schwarz and $u+1+v=2$ we obtain $L\le8w_2+4v$.

The sector values give $M-I=2\rho+4(W_3-W_2)$. For $b=1+s$, $s\ge0$, (1) implies
$$
\begin{aligned}
 (1+b)^2-\operatorname{Tr}Q(Y-(2+b)I)
 &=(2+s)^2v+8w_2-s\operatorname{Tr}Q(M-I-2\rho)\\
 &\ge (4+2s+s^2)v+8w_2-\tfrac43sL\\
 &\ge (1-\tfrac43s)L.
\end{aligned}
$$
Thus the missing breakpoint holds for $s\le3/4$, giving the channel comparison for $p\ge4d/(4d+7)$ after including the regions proved above.

## Two tests on the input

The full allowed parameter range follows for pure inputs satisfying either of the following criteria. Convexity also allows mixtures of such inputs.

First, the sum of the local purities may be at most $8/(d+2)$. Indeed the squared Hilbert-Schmidt norm is
$$
 \operatorname{Tr}M^2=(d+2)\sum_i\operatorname{Tr}\rho_i^2.
$$
The diagonal terms use the Schmidt spectra and a factor $d$ for the extra identity. Each cross trace is the purity of the shared site. Now $(x-1)_+\le x^2/4$ gives $T(M-I)\le2$.

Second, suppose the maximum squared product overlap is $1-\delta$ with $\delta\le2/123$. We give a direct Gram matrix proof. A sharper neighborhood by a different decomposition is proved in [companion note PC-ESP-01-A099](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A099/paper.md). Choose a best product vector as $|000\rangle$ and write
$$
 \psi=\sqrt{1-\delta}|000\rangle+\chi.
$$
Optimizing each factor separately kills all single excitations of $\chi$, where excitation means membership in $E_i=|0_i\rangle^\perp$. Write $\mu_i=\langle0_i|\chi\rangle$, $e_i=\|\mu_i\|^2$ and $e=\sum e_i\le\delta$. In this basis use a new column map with blocks $V_i z=z_i\otimes(\sqrt{1-\delta}|00\rangle+\mu_i)$. Taking all nonzero slices separately gives
$$
 M=VV^*+B,\qquad B=\sum_i B_i,\quad B_i=I_i\otimes R_i,\qquad
 R_i\ge0,\quad R_i|00\rangle=0,\quad \operatorname{Tr} R_i=\delta-e_i.
$$
Thus $\|B\|\le3\delta$. The Gram matrix of $[V,\sqrt B]$, minus the identity, is bounded above by the block diagonal matrix with first block
$$
 V^*V-I+V^*BV/(1-3\delta)
$$
and second block zero. This follows by taking the Schur complement against $I-B$ and using $(I-B)^{-1}\le I/(1-3\delta)$.

Split the domain of $V$ into the three zero columns and their complement. Their images have opposite parity of excitation count. The first Gram block is $(1-\delta)\mathbf1\mathbf1^*+\operatorname{diag}(e_i)$, with second eigenvalue at most $\delta$. The largest eigenvalue is convex and increasing in the $e_i$, so an upper bound is obtained at $(\delta,0,0)$. It is at most
$$
 \tfrac12(3-2\delta+\sqrt{9-20\delta+12\delta^2})\le3-\tfrac52\delta.
$$
The last inequality follows by squaring against $3-3\delta$. For $z\in E_i$ set $U_i z=z_i\otimes\mu_i$, $U=[U_i]_i$ as a horizontal concatenation. The second block after subtracting the identity is
$$
 K-D_0=U^*U-\delta I\le0,\qquad
 D_0=\operatorname{diag}((\delta-e_i)I_{E_i}).
$$
Here $\|U\|^2\le e$ by Cauchy-Schwarz. The diagonal blocks of $K$ vanish. The trace norm of $U_i^*U_j$ is at most $\sqrt{e_i e_j}$ by factoring through the common nonzero coordinate. As in (2), $T(K)\le\sum_{i<j}\sqrt{e_ie_j}\le e$.

Let $P_i$ project onto the columns $E_i$ of block $i$ and put
$$
 X_0=\sum_i P_i V^*B_i VP_i,\qquad
 Z=\sum_i(I-P_i)V^*B_i V(I-P_i).
$$
Young's inequality gives $V^*BV\le13 X_0+(13/12)Z$. Each $B_i$ kills single excitations at $i$, hence $X_0\le0\oplus\delta D_0$. To compute a bound for $\operatorname{Tr} Z$, the vacuum disappears. In a nonzero column at $j\ne i$ the single and triple parts have different status at $i$ so their cross term vanishes. The single parts give $2(1-\delta)e$ in total, counting each double excitation twice through the nonzero slices. For $j\ne i$, all terms from $\mu_j$ give
$$
 \operatorname{Tr}[(I_j\otimes|\mu_j\rangle\langle\mu_j|)B_i]\le e_j(\delta-e_i)
$$
by partial traces at $i,j$ and the trace product bound for positive matrices. For $i=j$ only the zero column remains and has the same upper bound. Thus $\operatorname{Tr}Z\le2(1-\delta)e+e(3\delta-e)\le2\delta$.

Set $\beta=13\delta/(1-3\delta)<1$. Convexity gives $T(K-(1-\beta)D_0)\le\beta T(K)$ by mixing $K-D_0$ with $K$. Separating the positive $Z$ term gives
$$
 T(M-I)\le 2-\tfrac52\delta+\delta\,\frac{13\delta+13/6}{1-3\delta}\le2,
$$
as $123\delta\le2$. This includes the degenerate product case.

## Reproduction and limits

From the code directory run **python swap-test.py** for exact scalar checks. For the optional numerical experiment use Python 3.12 with NumPy 2.3.5 and run **python tripartite.py**. It constructs complex states in dimensions two through five, including degenerate and nearly product inputs. It checks each prefix for four channel parameters, the linear entropy estimate and the indicated special cases, with absolute tolerance $10^{-8}$. The 656 inputs are a test for implementation and proof errors. No conclusion for all states follows by sampling.

The general positive-contraction case $d(1-p)/p>7/4$ for inputs outside the sufficient classes remains unresolved by this argument.
