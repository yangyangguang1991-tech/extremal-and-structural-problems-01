# A weighted variation bound for maximal directional moments

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A278

A weighted second variation for a spectral entropy functional forces a nonconstant stable density to have a large directional second moment. The proof combines a sharp one-coordinate multiplication bound with exact dependence of the degree-two terms on the moment matrix.

## Statement

For $n=3,4$ put $G=n!(-\Delta)^{-n/2}$, zero on constants, with eigenvalues $g_k=n![k(k+n-1)]^{-n/2}$ for $k\ge1$. Write $G_+$ for its restriction to degrees at least two, extended by zero on the remaining degrees. For a centered probability density $f$ on $S^n$ with uniform probability measure let

$$
 \mathcal F(f)=\langle f,G f\rangle-\int f\log f .
$$

**Context.** The question after [Zhou and Zou, Theorem 1.5](https://arxiv.org/pdf/2610.26691#page=7) concerns the best additive remainder for exponentials with zero first moment. The second-variation approach is motivated by [Gui, Li, Wei and Ye, Sections 3 and 4](https://arxiv.org/pdf/2608.13497#page=13) for the conformal operator. Here the variation is in a probability density and the operator is a spectral power of the Laplacian.

**Theorem.** Suppose $f$ is smooth, strictly positive, nonconstant and satisfies the constrained critical equation and stability inequality

$$
 \log f=2G f+\ell\cdot x+c,\qquad
 2\langle h,G h\rangle\le\int h^2/f
 \quad\text{if }\int h=\int xh=0 .
$$

Then

$$
 \max_{|v|=1}\int(v\cdot x)^2 f>M_0,\qquad
 M_0=\begin{cases}0.44,&n=3,\\0.368,&n=4.\end{cases}
$$

The hypotheses are necessary at a smooth positive constrained maximum by first and second variations, since the moment differentials are independent. Existence for the relaxed functional and its one-way relation to the exponential question are treated in [companion note PC-ESP-01-A277](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A277/paper.md). We prove the directional restriction directly. It leaves larger moments undecided.

## Harmonic identities

In eigenvector coordinates of $M=\int xx^\top f$ let $m_i$ be its eigenvalues, $d=n+1$, $F=f-1=\sum_{k\ge2} F_k$ the harmonic expansion, $u_k=\|F_k\|_2$ and $X_i v=\nabla x_i\cdot\nabla v$. Write $A_{i,k},B_{i,k}$ for the degree $k+1,k-1$ projections of $x_i F_k$. These are its only components. For a homogeneous harmonic polynomial $P$ of degree $k$, $x_iP-|x|^2\partial_i P/(2k+n-1)$ is harmonic. Consequently

$$
 \begin{aligned}
 X_i F_k&=-k A_{i,k}+(k+n-1) B_{i,k},\\
 \sum_i\|A_{i,k}\|_2^2&=a_k u_k^2,\qquad
 \sum_i\|B_{i,k}\|_2^2=b_k u_k^2,\\
 a_k&=\frac{k+n-1}{2k+n-1},\qquad b_k=\frac{k}{2k+n-1}.
 \end{aligned}
$$

The norm identities follow from $\sum x_i^2=1$ and $\sum x_i X_i F_k=0$. Also $\sum_i\langle A_{i,k},B_{i,k+2}\rangle=0$ by summing $\langle x_i F_k,x_i F_{k+2}\rangle$, since only degree $k+1$ overlaps. With $\mu=1/d$, $z_i=m_i-\mu$ and $V=\sum z_i^2$, the uniform fourth moments give

$$
 F_2=\tfrac12 d(d+2)\sum_i z_i x_i^2,\qquad
 u_2^2=\tfrac12 d(d+2)V.
$$

Indeed $\int x_i^2x_j^2=(1+2\delta_{ij})/[d(d+2)]$ and off-diagonal second moments vanish. Integration by parts gives $\int X_i f=0$ and $\int x_jX_i f=d M_{ij}-\delta_{ij}$. Therefore $h_i=X_i f-(d-1/m_i)x_i f$ are admissible tests.

## The commutator

Let $\Pi$ project onto degrees at least two. For $c_i=1/m_i-1>0$, $p_i=1/c_i$, set

$$
 \begin{aligned}
 Y_i&=X_i f-nx_i f,\qquad h_i=Y_i+c_i x_i f,\qquad
 T_i=\int x_i^2(\ell\cdot x) f,\\
 E_i&=G_+Y_i-\Pi X_iGf,\qquad
 Q_i=\langle h_i,Gh_i\rangle-\tfrac12\int h_i^2/f\le0 .
 \end{aligned}
$$

The identity needed below is

$$
 \begin{aligned}
 Q_i={}&c_i(d m_i-1)(1/2-dm_i g_2)+(1+c_i)T_i\\
 &+c_i^2\langle x_i f,G_+(x_i f)\rangle
       +\langle E_i,Y_i+2c_i x_i f\rangle .
 \end{aligned}
$$

Indeed differentiate the critical equation and use the constant and linear orthogonality of $h_i$. Then

$$
 Q_i=\langle E_i,h_i\rangle+c_i\langle G_+(x_i f),h_i\rangle
                  +\tfrac12\int h_i x_i(\ell\cdot x).
$$

The last integral before the factor $1/2$ is $(2+c_i)T_i$ by integration by parts and centering. Also $\Pi(x_i f)=x_i f-dm_i x_i$, $\int x_i X_iGf=g_2(dm_i-1)$, the latter by integration by parts against the degree-two polynomial $dx_i^2-1$. Consequently

$$
 \langle G_+Y_i,x_i f\rangle
 =\langle E_i,x_i f\rangle+\tfrac12(dm_i-1+T_i)-dm_i g_2(dm_i-1).
$$

Substitution proves the identity.

At output degree $k+1$ for $k\ge2$ write $A=A_{i,k}$, $B=B_{i,k+2}$ and

$$
 r_k=k g_k/g_{k+1}-(k+n),\qquad
 t_k=k+1-(k+n+1)g_{k+2}/g_{k+1}.
$$

The components of $Y_i,E_i$ are $-(k+n)A+(k+1)B$ and $g_{k+1}(r_k A+t_k B)$, respectively. At degree two only $B_{i,3}$ occurs, with $t_1>0$ by the formula below. Multiply the last inner product of the identity by $p_i^2$ and divide this output by $g_{k+1}$. The result, writing $p=p_i$, is

$$
 \begin{aligned}
 &(2p-(k+n)p^2)r_k\|A\|^2+(2p+(k+1)p^2)t_k\|B\|^2\\
 &\hspace{20mm}+\gamma_k(p)\langle A,B\rangle,\\
 \gamma_k(p)&=(2p+(k+1)p^2)r_k+(2p-(k+n)p^2)t_k .
 \end{aligned}
$$

## Bounds for the coefficients

Suppose $m_i\le M_0$ for all $i$ and write $P=M_0/(1-M_0)$. Then $p_i\le P$. Direct substitution gives

$$
 0<r_k\le U_k=
 \begin{cases}
 (k+3)(2k+3)/(2k(k+2)^3),&n=3,\\
 4(k+4)/(k(k+3)^2),&n=4,
 \end{cases}
 \quad t_k=\frac{(k+1)r_{k+1}}{k+1+n+r_{k+1}} .
$$

In dimension four $r_k=U_k$. In dimension three $r_k=(k+3)(\sqrt{1+z}-1)$ for $z=(2k+3)/(k(k+2)^3)$. Since $\sqrt{1+z}\le1+1/k$, we have $r_k\ge U_k/(1+1/(2k))$. Both expressions $kU_k$ decrease for $k\ge2$ by differentiation. Hence $r_{k+1}<r_k$ there and $(k+n)t_k<(k+1)r_k$. Thus $\gamma_k$ is increasing for $p\ge0$. Since $2P-(k+n)P^2<0$,

$$
 0\le\gamma_k(p_i)\le\gamma_k(P)\le(2P+(k+1)P^2)U_k .
$$

The coefficient on $\|B\|^2$ is nonnegative. By concavity in $p$, the coefficient on $\|A\|^2$ is at least

$$
 C_k=(2P-(k+n)P^2)U_k,
$$

and even at least $C_k p_i/P\ge C_k m_i/M_0$ since $C_k<0$.

Sum $p_i^2Q_i$. The pure $G_+$ term contributes $\sum_{k\ge2}a_k g_{k+1}u_k^2+\sum_{k\ge3}b_k g_{k-1}u_k^2$ by orthogonality. From every mixed coefficient subtract $\gamma_k(P)/2$ without changing the sum. Cauchy and $\sqrt{a_k b_{k+2}}\le0.52$ give the absolute bound $e_k u_k u_{k+2}$ at output $k+1$, where

$$
 e_k=0.26(2P+(k+1)P^2)U_k g_{k+1}.
$$

Here $4a_k b_{k+2}=1+(n-1)(5-n)/((2k+n-1)(2k+n+3))$.

## The linear multiplier and a directional norm

For unit $v$, let $x_v=v\cdot x$ and $X_v=\sum v_i X_i$. Differentiate the critical equation with $X_v$, multiply by $f$ and integrate. Combining $-k g_k$ with $(k+n)g_{k+1}$ gives

$$
 v^\top(I-M)\ell=-2\int f X_vG f
   =2\sum_{k\ge2}r_k g_{k+1}\int x_v F_k F_{k+1}.
$$

We need the directional norm bound

$$
 \left|\int x_v F_k F_{k+1}\right|
 \le\sqrt{\frac{(k+1)(k+n-1)}{(2k+n-1)(2k+n+1)}}\,u_k u_{k+1}
 \le\tfrac12u_k u_{k+1}.
$$

To verify the first inequality, separate variables $x=(t,\sqrt{1-t^2}\,\omega)$ with axis $v$. In degree $k$ the orthogonal summands take the form

$$
 (1-t^2)^{j/2} C_{k-j}^{\alpha}(t)Y_j(\omega),\qquad
 \alpha=j+(n-1)/2,\quad 0\le j\le k,
$$

where $Y_j$ runs through the degree-$j$ harmonics of $S^{n-1}$ and $C_l^\alpha$ denotes the Gegenbauer polynomial. Substitution in $(1-t^2)\partial_t^2-nt\partial_t+(1-t^2)^{-1}\Delta_\omega$ gives the eigenvalue $-k(k+n-1)$. Summing the angular dimensions gives the full degree-$k$ dimension $\binom{n+k}{n}-\binom{n+k-2}{n}$. Multiplication by $t$ preserves each angular channel. The recurrence

$$
 2(l+\alpha)t C_l^\alpha=(l+1)C_{l+1}^\alpha+(l+2\alpha-1)C_{l-1}^\alpha
$$

follows by differentiating the generating function $(1-2tz+z^2)^{-\alpha}$ in $z$, with $C_{-1}^\alpha=0$. By self-adjointness the square of the upward coefficient in the orthonormal basis is the product of the raw upward and reverse coefficients. With $l=k-j$ this gives

$$
 \frac{(k-j+1)(k+j+n-1)}{(2k+n-1)(2k+n+1)} .
$$

The maximum occurs at $j=0$ and is at most $1/4$ since $n\ge3$. This proves the required estimate without inferring an individual operator norm from a sum over coordinates.

Taking $v$ along $\ell$ if nonzero gives $(1-M_0)|\ell|\le\sum U_k g_{k+1}u_k u_{k+1}$. Subtract half the upper bound of $\sum_i m_i x_i^2/(1-m_i)^2$ when integrating against $(\ell\cdot x) f$, by centering. Hence

$$
 \left|\sum_i p_i^2(1+c_i)T_i\right|\le
 \frac{M_0|\ell|}{2(1-M_0)^2}\le\sum_{k\ge2} h'_k u_k u_{k+1},\quad
 h'_k=\frac{M_0 U_k g_{k+1}}{2(1-M_0)^3}.
$$

## A sharper degree-two estimate

The first terms of the commutator identity, after weighting and summing, give exactly

$$
 d\left[d g_2 V-\frac{d g_2-1/2}{1-\mu}\sum_i\frac{z_i^2}{1-m_i}\right]
$$

by $\sum z_i=0$ and $p_i^2 c_i=p_i$. Here $dg_2>1/2$. For $V>0$, let $b=\max_i m_i$, $s=(1-b)/(d-1)$. The following two bounds use the same extremal spectrum $(b,s,\ldots,s)$.

$$
 \frac1V\sum_i\frac{z_i^2}{1-m_i}\le
 R=\frac{1-\mu}{1-M_0}+\frac{\mu}{1-(1-M_0)/(d-1)},\qquad
 \frac1V\sum_i m_i z_i^2\le S=\mu+\frac{d-2}{d-1}(M_0-\mu).
$$

Indeed, for $\phi(t)=(t-\mu)^2/(1-t)$ add

$$
 \frac{(1-\mu)^2(b-t)(t-s)^2}{(1-b)(1-s)^2(1-t)}
$$

to get a quadratic majorant on $[0,b]$ by cancellation at $t=1$. For $\phi(t)=t(t-\mu)^2$ add $(b-t)(t-s)^2$ instead. Each resulting quadratic $q$ has $q(\mu)\ge0$. Then $\sum_i q(m_i)/V$ is a constant plus $d q(\mu)/V$, largest when $V$ is smallest. At fixed maximum $b$, Cauchy minimizes $V$ when the remaining coordinates equal $s$, where the two majorants are exact. Evaluating there gives the displayed bounds with $b$ in place of $M_0$. Both right sides increase for $b\ge\mu$, as is seen by differentiation. The first term in the weighted sum is therefore at least $L u_2^2$, where

$$
 L=\frac2{d+2}\left[d g_2-\frac{d g_2-1/2}{1-\mu} R\right].
$$

For the upward part retain the directional weights. We have

$$
 \frac{\|A_{i,2}\|^2}{u_2^2}
   =\frac1{d+4}\left(1+\frac{2d}{d+2}\frac{z_i^2}{V}\right).
$$

Indeed $\int x_i^2 F_2^2/u_2^2=(1+4z_i^2/V)/(d+4)$ by the spherical sixth moments. These follow by dividing the independent standard Gaussian moments by the sixth radial moment $d(d+2)(d+4)$. The downward projection is $d z_i x_i$, contributing $2z_i^2/((d+2)V)$. Thus $\sum_i(m_i/M_0)\|A_{i,2}\|^2\le A_* u_2^2$ for

$$
 A_*=\frac{1+2d S/(d+2)}{(d+4)M_0}.
$$

When $V=0$ all inequalities after multiplication by $u_2^2$ hold trivially. The use of the sixth moments avoids assigning the worst eigenvalue to every coordinate.

## Positivity

Collecting the estimates gives

$$
 0\ge\sum_i p_i^2 Q_i\ge
 \sum_{k\ge2}(D'_k u_k^2-e_k u_k u_{k+2}-h'_k u_k u_{k+1}),
$$

$$
 D'_2=(a_2+A_* C_2)g_3+L,\qquad
 D'_k=a_k(1+C_k)g_{k+1}+b_k g_{k-1}\quad(k\ge3).
$$

Use $w_2=8,v_2=27/2$ for $n=3$ and $w_2=11/4,v_2=27/4$ for $n=4$, with all other weights one. Put $e_k=h'_k=0$ below $k=2$. By $2ab\le a^2/w+w b^2$ it suffices that

$$
 J_k=D'_k-\tfrac12(e_k/w_k+h'_k/v_k+w_{k-2}e_{k-2}+v_{k-1}h'_{k-1})>0.
$$

Run **python -B weighted-check.py** in the code directory. Integer square roots enclose $g_k$ to $10^{-18}$ using the square of its formula. Since $R>1-\mu$, use the upper endpoint for $g_2$ in $L$. The rational check gives $J_2/g_2>1/400$ and $J_k/g_k>1/100$ for $3\le k\le11$.

For $k\ge10$, $U_k\le4/k^2$, $P<0.8$ and $M_0/(2(1-M_0)^3)<1.26$. Thus $1+C_k\ge1-0.64(k+4)4/k^2>0$, $e_k<0.09g_{k+1}$ and $h'_k<0.051g_{k+1}$. For $k\ge12$, $b_k>0.42$ and $g_{k-1}/g_k<1.6$ by the decreasing ratios, bounded at $k=12$ by $(12\cdot15/(11\cdot14))^2$ in both dimensions. Therefore

$$
 J_k/g_k>0.42-(0.09\cdot2.6+2\cdot0.051)/2>0 .
$$

All $u_k$ must vanish, contrary to nonconstancy.

**Comparison check.** The included **node 155C-verify.cjs** reproduces a coarser estimate with $M_0=0.42,0.35$, $w_2=2,v_2=3$, $A_*$ replaced by $a_2$ using the unweighted bound, and $R$ replaced by $(1-\mu)/(1-M_0)+1/(d-1)$, which is larger. The Python certificate is the one for the strengthened theorem.
