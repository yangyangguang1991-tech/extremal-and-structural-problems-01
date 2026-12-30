# An endpoint criterion for second singular values and a boundary variation

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A316

We bound a second singular value using only the entries and ordered second minors of two endpoint matrices. This permits some multipliers with negative minors. We also give a direct expansion of the moving-boundary score in the application to [Heilman's symmetric two-set problem](https://arxiv.org/pdf/1511.00382#page=4). For the full extremal arguments see [companion note PC-ESP-01-A308](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A308/paper.md) and [companion note PC-ESP-01-A309](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A309/paper.md).

## The criterion

For positive $m\times n$ matrices $A,B$, $m,n\ge2$, put $R_{ij}=A_{ij}/B_{ij}$ and

$$
        D_M(i,k;j,l)=M_{ij}M_{kl}-M_{il}M_{kj},\qquad i<k,\quad j<l .
$$

Assume all these $D_B$ are strictly positive and $R$ is nonincreasing in both indices. If a constant $\lambda>0$ satisfies

$$
                 D_A(i,k;j,l)\ge\lambda R_{ij}D_B(i,k;j,l)
$$

on every such rectangle, then $s_2(A)\ge\lambda s_2(B)$.

If $D_R\ge0$, one may take $\lambda=R_{mn}$ since $D_A\ge R_{ij}R_{kl}D_B$. This recovers the non-strict bound of [companion note PC-ESP-01-A307](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A307/paper.md) without differentiating singular values. For example, take

$$
      B=\begin{pmatrix}2&1\\1&2\end{pmatrix},\qquad
      R=\begin{pmatrix}3&2\\2&6/5\end{pmatrix}.
$$

Here $\det R=-2/5$ but $\det A=52/5$, and the criterion holds with $\lambda=52/45>1$.

For the classical Gantmacher-Krein theory see [Pinkus, Chapter 5](https://www.cambridge.org/core/books/abs/totally-positive-matrices/eigenvalues-and-eigenvectors/934B1F09D83484611D468626096798B9). We give the compound-matrix argument we need, which uses minors only up to order two.

## The two singular vectors

Let $K$ have at least two rows and two columns, positive entries and strictly positive ordered minors of order two. Perron-Frobenius applied to its two Gram matrices gives a simple leading singular value $s_1$ and matched positive unit vectors $u_1,v_1$. The second exterior power of $K$ also has positive entries, indexed by increasing pairs. The singular value decomposition shows that the largest singular value there is $s_1s_2$, with all pairwise products of distinct indices in the list of singular values. Thus $s=s_2>0$ is simple. For matched unit vectors $u,v$,

$$
              Kv=su,\qquad K^\top u=sv .
$$

The matched leading vectors $u_1\wedge u,v_1\wedge v$ have all coordinates strictly of one sign, the same sign on both sides. We can therefore choose $u,v$ so that both $u_i/(u_1)_i$ and $v_j/(v_1)_j$ are strictly decreasing. Orthogonality forces a positive part followed by a negative part on each side, with at most one intervening zero.

## Compressing to two ordered blocks

Apply the preceding argument to $K=B$. Form $U$ with columns the positive and absolute negative parts of $u$, each normalized separately. Form $V$ similarly from $v$. Both have orthonormal columns with ordered disjoint supports. Write $\widehat M=U^\top M V$. Multiplying the two singular vector equations by $U^\top,V^\top$ yields a matched singular pair at $s_2(B)$ for $\widehat B$, since the original vectors belong to the respective column spaces. The compressed vectors have opposite signs in their two coordinates, so positivity of $\widehat B$ rules out the leading singular value. Hence

$$
                s_2(\widehat B)=s_2(B),\qquad s_2(A)\ge s_2(\widehat A),
$$

the latter by compression, for example by compressing a best rank-one approximation in operator norm.

Write $p_i,p'_k$ for the respective columns of $U$, and $q_j,q'_l$ for those of $V$. On the first row block times the first column block use the probability measure $\nu$ proportional to $p_i q_j B_{ij}$. Conditional on column $j$, the row index increases in stochastic order with $j$ because for a later column $l$ the likelihood ratio is proportional to $B_{il}/B_{ij}$, increasing in $i$. This implication follows by taking the covariance of an increasing statistic with the likelihood ratio. The covariance is nonnegative by the independent-copy difference formula. The same holds with the indices exchanged.

Under $\nu$ two functions nonincreasing in both arguments have nonnegative covariance. Indeed their conditional covariance given the column is nonnegative, and both conditional means are nonincreasing in the column by the preceding stochastic order. A second application of the univariate covariance inequality suffices.

Set $r=\mathbb E_\nu R=\widehat A_{11}/\widehat B_{11}$. All four compressed ratios are at most $r$. To see this, within either fixed row block the weighted ratio for a single column is decreasing in the weak sense as the column increases, by the conditional order and the two monotonicities of $R$. Averaging these ratios with positive denominator weights preserves their order across the separated column blocks. The transposed argument orders the two row blocks. Thus $s_1(\widehat A)\le r s_1(\widehat B)$, since one can bound the bilinear form on unit vectors by using their componentwise absolute values.

## Determinants

Fix $k,l$ in the second blocks. On the first blocks put

$$
       W_{ij}=\frac{D_B(i,k;j,l)}{B_{ij}}
              =B_{kl}-\frac{B_{il}B_{kj}}{B_{ij}} .
$$

This is nonincreasing in both arguments by the ordered minor assumption. Consequently $\mathbb E_\nu(RW)\ge r\mathbb E_\nu W$. Multiply the assumed minor inequality by $p_iq_j$ and sum. After this covariance bound multiply by $p'_k q'_l$ and sum over the remaining indices. Multilinearity gives

$$
                    \det\widehat A\ge\lambda r\det\widehat B>0 .
$$

Each determinant is the product of the two singular values. The top singular value bound and compression now prove the criterion.

## Oriented integrals for moving boundaries

In marginal probability coordinates on $(0,1)^2$ let the joint law have smooth density $K(u,v)$. For indicators $f,g$ suppose $U=Kg,V=K^\top f$ are continuously differentiable near the finitely many moving endpoints and the two sets locally coincide with upper level sets of these potentials. At crossings $u_i,v_j$ use signs $\epsilon_i,\eta_j$ equal to one for exits and minus one for entries, reading left to right. Move the endpoints by $x_i=h\epsilon_i a_i,y_j=h\eta_j b_j$. For small $|h|$ the affected intervals are disjoint on each axis and the mass changes are exactly $h\sum a_i,h\sum b_j$. By bilinearity the score change equals

$$
 \begin{aligned}
 &\sum_i\epsilon_i\int_{u_i}^{u_i+x_i} U(u)\,du
       +\sum_j\eta_j\int_{v_j}^{v_j+y_j} V(v)\,dv\\
 &\quad+\sum_{ij}\epsilon_i\eta_j
       \int_{u_i}^{u_i+x_i}\int_{v_j}^{v_j+y_j}K(u,v)\,dv\,du .
 \end{aligned}
$$

The oriented limits include negative movements. Since $\epsilon_i U'(u_i)=-|U'(u_i)|$ and similarly for $V$, the second derivative is

$$
       -\sum_i |U'(u_i)|a_i^2-\sum_j |V'(v_j)|b_j^2
                   +2\sum_{ij} K(u_i,v_j)a_i b_j .
$$

With $a_i=p_i z_i,b_j=q_j w_j$ for the marginal densities at the corresponding radii, the first coefficients become $p_i$ times the absolute radial derivatives and similarly on the second side. The mixed coefficients use twice the joint radius density. If only the total mass is fixed, require $\sum a_i+\sum b_j=0$ and subtract $F_s''(a)(\sum a_i)^2$ for a comparison function $F_s$ of the first mass. This computation includes vanishing endpoint derivatives. The compactness and summability required to apply it to actual optimizers are separate analytic steps.
