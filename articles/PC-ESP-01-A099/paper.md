# Two sufficient conditions for majorization of compatible tripartite marginals

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A099

For three sites of common dimension $d\ge2$ put $A_i=I_i\otimes\rho_{\widehat i}$ and $M=A_1+A_2+A_3$, with tensor factors always in site order. The three two-body states are marginals of the same state $\rho$. We study the equal-weight case with a uniform reference factor. [Song and Chen, Proposition 3](https://arxiv.org/pdf/2603.25410#page=3) cover arbitrary nonnegative weights for qubits. The incompatible example in that paper does not address this problem.

For a pure state $\rho=|\psi\rangle\langle\psi|$ write $\ell_i=\|\rho_i\|$, $r_i=\operatorname{Tr}\rho_i^2$ and let $P$ be the maximum squared overlap with a unit product vector. We prove that either condition
$$
 \max_i\ell_i\le1/\sqrt2,\qquad\text{or}\qquad P\ge41/50
$$
implies $T(M-I)\le2$, where $T(X)=\operatorname{Tr}X_+$. Since $M\ge0$ and $\operatorname{Tr}M=3d$, this is equivalent to majorization by one eigenvalue three, $3(d-1)$ ones and all remaining entries zero. Indeed the required prefix bounds are $\min(k+2,3d)$, and $T(M-I)$ is the largest prefix excess over $k$, allowing $k=0$. Convexity of $T$ by its variational formula over projections gives the same conclusion for mixtures of qualifying inputs.

## A bound using local spectra

Let $V=[\sqrt{A_1},\sqrt{A_2},\sqrt{A_3}]$, $K=V^*V-\operatorname{diag}(A_i)$ and $\mathcal E$ be the block diagonal projection. Then $\mathcal EK=0$ and $\|K\|_2^2=2\sum_i r_i$ in Hilbert-Schmidt norm. Indeed tracing $A_i A_j$ over sites $i,j$ gives the trace of the square of the remaining marginal.

For $X\ge0$, $X\le3\mathcal E X$ by Cauchy-Schwarz on the three images under $\sqrt X$. Multiplying by $X$ and tracing shows $\|X\|_2^2\le3\|\mathcal E X\|_2^2$. Hence
$$
 \|K_+\|_2^2=\operatorname{Tr}[K(K_+-\mathcal E K_+)]
 \le\sqrt{2/3}\,\|K\|_2\|K_+\|_2.
$$
As $\|A_i\|=\ell_i$ by Schmidt decomposition, with $\ell=\max_i\ell_i<1$ we get
$$
 T(M-I)=T(V^*V-I)\le T(K-(1-\ell)I)
 \le\frac{\|K_+\|_2^2}{4(1-\ell)}
 \le\frac{\sum_i r_i}{3(1-\ell)}.
$$
Here $(x-a)_+\le x_+^2/(4a)$ for $a>0$. For $\ell\le1/2$ use $r_i\le\ell$. For $1/2\le\ell\le1/\sqrt2$, concentration of probability into entries of size at most $\ell$ gives $r_i\le\ell^2+(1-\ell)^2\le2(1-\ell)$. This proves the first criterion.

An asymmetric form, for $a_i=1-\ell_i$ and positive denominators, is
$$
 T(M-I)\le\sum_{i<j}\frac{r_k}{a_i+a_j+\sqrt{a_i a_j}},
$$
where $k$ is the remaining site. For a projection $Q=UU^*$ with $U$ an isometry define $z_{ij}=\|Q_{ij}\|_2$, $t_i=\operatorname{Tr}Q_{ii}^2$. We have $\operatorname{Tr}Q_{ii}=t_i+\sum_{j\ne i}z_{ij}^2$ and $z_{ij}^2\le\sqrt{t_i t_j}$ by Cauchy-Schwarz on $U_i^*U_i,U_j^*U_j$. Hence $\sum_i a_it_i\ge\sum_{i<j}\sqrt{a_ia_j}\,z_{ij}^2$ by allocating half of each term to each incident pair. Bound the cross terms by $2\sqrt{r_k}z_{ij}$ and complete each square to obtain the stated bound.

## Near a best product state

Choose bases so the best product vector is $|000\rangle$, and write $p=P$, $\delta=1-p$. The product case is immediate. Assume $0<\delta\le9/50$. Optimization in each coordinate with the others fixed eliminates single excitations. Here an excitation means membership in $E_i=|0_i\rangle^\perp$. Write $\mathcal H_m$ for the space with exactly $m$ excitations, and
$$
 \psi=\sqrt p\,|000\rangle+\mu+\omega,\qquad
 \mu\in\mathcal H_2,\quad\omega\in\mathcal H_3,\quad
 e=\|\mu\|^2,\quad f=\|\omega\|^2,\quad e+f=\delta.
$$
For each $i$, let $\mu_i=\langle0_i|\mu\rangle$. Take nonzero-coordinate slices at $i$ of $\mu,\omega$ as columns of $X_i,Y_i$, respectively. They have orthogonal ranges, in the opposite single and double spaces. Thus $\sum_i\|X_i\|_2^2=2e$ and $\|Y_i\|_2^2=f$.

The zero-coordinate slices give $VV^*$ with column blocks $V_i z=z_i\otimes(\sqrt p|00\rangle+\mu_i)$. The remaining part of $M$ is
$$
 B=\sum_i I_i\otimes(X_i+Y_i)(X_i+Y_i)^*,\qquad \|B\|\le2e+3f.
$$
It kills the vacuum. Let $U_i z=z_i\otimes\mu_i$ for $z\in E_i$, $U=[U_1,U_2,U_3]$. Cauchy-Schwarz gives $\|U\|^2\le e$. On $\mathcal W=\mathcal H_0^\perp$ the compression of $VV^*$ splits into the double block $\bigoplus_i|\mu_i\rangle\langle\mu_i|$ and the single and triple block
$$
 \begin{pmatrix}pI&\sqrt p\,U^*\\\sqrt p\,U&UU^*\end{pmatrix}.
$$
The latter has norm at most $p+e\le1$. Thus the compression $M_{\mathcal W}$ has norm at most $1+3\delta-e$. The vacuum diagonal is $3p$ with coupling $\sqrt p\,\mu$. The gap is at least $2-6\delta+e>0$. By the Schur complement at the largest eigenvalue, which is at least $3p$, and interlacing,
$$
 \lambda_1(M)\le3p+\frac{pe}{2-6\delta+e},\qquad
 T(M-I)\le\lambda_1(M)-1+T(M_{\mathcal W}-I).
$$

### Estimating the compression

With site $i$ zero, its term of $B$ couples the single and double spaces. With that site nonzero it couples the double and triple spaces. Let $B_1$ be the single compression of $B$ and let $C$ map singles to doubles in $B$. Then
$$
 B_1\ge0,\quad \operatorname{Tr}B_1=2e,\qquad
 \|C\|_2^2=\sum_i\|Y_i X_i^*\|_2^2\le2ef.
$$
The equality is crucial. The three ranges have different missing sites and are orthogonal, even when their domains overlap.

Only on the nonzero-site terms apply Young's inequality with $\gamma=3\delta/(1-3\delta)$, multiplying the double $X_i X_i^*$ part by $1+\gamma$ and the triple $Y_iY_i^*$ part by $1+1/\gamma$ to remove the coupling. Before this change the double compression of $M$ is at most $3\delta I$. The zero-slice columns cost at most $e$, the nonzero-site $X_i$ terms at most $2e$ and the zero-site $Y_i$ terms at most $f$ because their ranges are orthogonal. The enlarged block is bounded by $L I$ with $L=3\delta+2\gamma e$.

After subtracting the identity, the single and triple block apart from $B_1$ is at most
$$
 \begin{pmatrix}
 -\delta I&\sqrt p\, U^*\\
 \sqrt p\,U&UU^*+3(1+1/\gamma)fI-I
 \end{pmatrix}\le0.
$$
The Schur condition is $\|U\|^2/\delta+3(1+1/\gamma)f\le1$, which follows from $e+f=\delta$. For $x=e/\delta$ we have
$$
 (1-L)/\delta\ge23/9-(54/23)x>0.
$$
A further Schur complement against the double block leaves the positive upper bound $B_1+C^*C/(1-L)$ on singles and zero elsewhere. Combining the trace and eigenvalue estimates gives
$$
 T(M-I)\le2-3\delta+\delta\left[\left(2+\frac{41}{46+9x}\right)x+
 \frac{2x(1-x)}{23/9-(54/23)x}\right].
$$
Indeed $(1-\delta)/(2-6\delta+\delta x)$ increases with $\delta$. For $x\le7/12$ the bracket is at most $3(7/12)+1/2$, since the last denominator exceeds one. For $x\ge7/12$ the first coefficient is at most $14/5$. Clearing the positive denominator, the desired comparison with three reduces to
$$
 8874x^2-16766x+7935\ge0.
$$
The discriminant is $-562004$. This proves the second criterion, including its endpoint.

## Channel implication

For the [depolarizing channel question of Song and coauthors](https://arxiv.org/pdf/2609.37240#page=2) put $q=p/d$, $t=1-p$. The three-site output is $q^3I+tq^2\sum_i\rho_i+t^2 q M+t^3\rho$ with identities on omitted sites. For $0\le p\le1$ all coefficients are nonnegative. Independent pure decompositions of the one-site marginals give majorization for their sum. The input is majorized by a pure state. The reference terms for the product input are ordered by the number of zero coordinates, so subadditivity of each largest-eigenvalue sum gives the channel comparison. The [independent interval in PC-ESP-01-A098](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A098/paper.md) also treats inputs outside the two criteria. The argument here does not decide alignment for every compatible triple.

## Reproduction and limits

From the code directory run **python swap-test.py** for exact scalar checks. For the optional numerical experiment use Python 3.12 with NumPy 2.3.5 and run **python tripartite.py**. It constructs complex states in dimensions two through five, including degenerate and nearly product inputs. It checks each prefix for four channel parameters, the linear entropy estimate and the indicated special cases, with absolute tolerance $10^{-8}$. The 656 inputs are a test for implementation and proof errors. No conclusion for all states follows by sampling.
