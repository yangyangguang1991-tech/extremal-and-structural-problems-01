# An explicit high-degree first-deviation bound for polynomial critical points

## Result and scope

Let $P$ have degree $n\ge2$ with complex roots $z_i$ and critical points $w_j$, each listed with multiplicities. Put
$$
 h=\max_i\min_j|z_i-w_j|,\qquad \sigma_1=\min_{c\in\mathbb C}\frac1n\sum_i|z_i-c|.
$$

**Proposition.** If $n\ge10^{22}$, then $h\le \sigma_1$.

We give a sufficient degree threshold. The argument quantifies the product method of [A077](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A077/paper.md). We use a shifted coefficient to estimate the integrated error, bound the second endpoint separately, and prove a uniform lower bound of $1/64$ for an auxiliary polynomial on the closed unit disk. No compactness argument or numerical integration is needed.

For the conjecture see [Khavinson, Pereira, Putinar, Saff and Shimorin](https://arxiv.org/abs/1010.5167). [Teng Zhang, Theorem 1.4](https://hexagonmath.org/pdf/2612.04066v1#page=2) states the stronger conclusion for every degree. We prove only the stated high-degree case independently. The normalized segment identity also appears in [Zhang, equations (1.2) and (1.6)](https://hexagonmath.org/pdf/2612.04066v1#page=3).

## 1. Geometry at a violating root

Suppose $h>\sigma_1$. A minimizing center exists by continuity and growth at infinity. The root list is nonconstant, so after translation, dilation, rotation and division by the leading coefficient we can take $P$ monic with minimizing center zero,
$$
 \sum_i|z_i|=n,\quad z_1=t\ge0,\quad |t-w_j|>1\quad(1\le j\le m=n-1).
$$
Thus $t$ is a simple root and $|P'(t)|=n\prod_j|t-w_j|>n$.

The compression of $\operatorname{diag}(z_i)$ to the orthogonal complement of the constant vector has characteristic polynomial $P'/n$. In a basis beginning with the normalized constant vector, the first principal cofactor of the characteristic matrix is $P(z)\sum_i(z-z_i)^{-1}/n$ off the zeros, which proves the polynomial identity. In an orthonormal Schur basis of the complement the diagonal entries of the compression are $w_j=\sum_i|u_{ij}|^2z_i$. Each column of weights sums to one and each row sums to $m/n$ by the diagonal of the projection. This is the elementary compression argument behind the convex majorization in [Malamud, Theorem 4.6](https://arxiv.org/pdf/math/0304158#page=19). Thus
$$
 \sum_j|w_j|\le m,\qquad m^{-1}\sum_jw_j=n^{-1}\sum_i z_i.
$$
In particular $0<t\le n$.

Choose unit directions $\nu_i=z_i/|z_i|$ at nonzero roots and vectors in the closed unit disk at zero roots so that $\sum_i\nu_i=0$. Indeed, the directional derivative condition at the minimizing center says that the sum of the unit directions has modulus at most the number of zero roots. For $|z|\le1/32$ we have
$$
 \log |P(z)|\le n|z|^2.
$$
To see this, for $\rho=|z_i|\ge1/2$ bound $\log |z_i-z|$ above by $|z_i-z|-1$, then bound the square root by its tangent at $\rho^2$. This gives $\rho-1-\Re(z\overline{\nu_i})+|z|^2/(2\rho)$. For smaller $\rho$, the estimate $\log(\rho+1/32)\le\rho-1-1/32$ follows by checking the increasing difference at $1/2$. At a zero the logarithm is interpreted as minus infinity. Summation gives the claim.

Cauchy's estimates on circles of radius $1/\sqrt n$ now imply
$$
 |P'(z)|\le\sqrt n\, e^{(1+\sqrt n|z|)^2},\quad
 |P''(z)|\le2n e^{(1+\sqrt n|z|)^2}
 \quad (|z|\sqrt n\le 650).
$$
Here $651/\sqrt n<1/32$, so all the circles used are inside the disk.

## 2. Product identities

Set
$$
 \ell_j=\frac{t}{t-w_j},\quad x_j=1-\ell_j,\quad
 \Lambda=\sum_j\ell_j,\quad Q=\sum_j|\ell_j|^2,\quad
 R(s)=\prod_j(1-s\ell_j)=\frac{P'(t(1-s))}{P'(t)},\quad I=\int_0^1 R(s)\,ds .
$$
A subscript on $R$ omits the indicated factors. Write $y_j=|x_j|$ and $b=m^{-1}\sum_j y_j$. We have $|\ell_j|<t$, $y_j\le |w_j|$, $b\le1$, $|\Lambda|\le\min(mt,2m)$ and
$$
 \frac{mt^2}{(1+t)^2}\le Q\le\min(mt^2,2mt).
$$
The lower estimate uses Jensen's inequality for $t^2/(t+|w_j|)^2$ and the upper estimate uses $\sum|\ell_j|\le\sum (1+y_j)$. If $V=\sum_i (|z_i|-1-\log |z_i|)$, allowing infinity, integration gives
$$
 I=-\frac{P(0)}{tP'(t)},\qquad n|I|\le e^{-V}/t\le\min(1/t,e^{1-t}),\qquad |R(1)|\le3/\sqrt n.
$$
The last estimate follows from the derivative bound at zero. The inequality with $e^{1-t}$ retains only the summand in $V$ belonging to $t$. Differentiating without division gives
$$
 R'+\Lambda R=-s\sum_j\ell_j^2R_j.
$$

We first treat $t<2\cdot10^{-6}n$. If $t\ge10$ and $b\le0.9$, then after any one omission the average of the remaining $y_i$ is below $0.91$. Hence $|R_j(s)|\le \exp(-0.08ms)$ on $[0,1]$ by the arithmetic-geometric mean inequality. Integration yields
$$
 |1-\Lambda I|\le3/\sqrt n+Q/(0.08m)^2<0.001.
$$
This contradicts $|\Lambda I|\le2e^{1-t}<0.001$.

## 3. Uniform bounds on the remaining products

Use
$$
 D_0=\sum_j(y_j-1)^2,\quad D_1=\sum_j(y_j-\Re x_j),
 \qquad Q=D_0+2D_1,\qquad D_1\le\Re\Lambda.
$$
For any subset of the indices, denote the sums over the subset by primes in this paragraph. For the full product or a product after one omission,
$$
 \log|\text{product}|\le 1-
 \frac{s^2D'_0}{2(1+st)}
 -\frac{s(1-s)D'_1}{(1+st)^2}. \tag{1}
$$
In fact, $|1-s+sx|^2=(1+s(y-1))^2-2s(1-s)(y-\Re x)$. Apply $\log(1-z)\le-z$ to the relative loss and use
$\log(1+u)\le u-u^2/(2(1+\max(u,0)))$ for $u>-1$, obtained by integrating $u/(1+u)$. The linear terms sum to at most one, since omitting a term can cost at most one and $b\le1$. Vanishing factors obey the upper bound by a limit.

Put $v=s\sqrt Q$, $\epsilon=t/\sqrt Q$. In the estimates below $\sqrt Q$ need not be large when $t$ is small.

**Bounded targets.** For $t\le 10$ we have $\epsilon\le11/\sqrt m<1.2\cdot10^{-10}$. When $\sqrt Q\ge640$ and $s\le1/2$, (1) bounds both products by $\exp(1-v^2/100)$, since $1+st\le6$ and $D'_0+2D'_1\ge Q-100$. The same estimate holds on $s\ge1/2$ if $D_0\ge Q/2$, using the first loss alone. The integral of $(1+v)$ times this bound from 100 to infinity is less than $10^{-20}$.

**Larger targets.** For $10\le t<2\cdot10^{-6}n$ with $b>0.9$, we have
$$
 \sum_j y_j(1-|\ell_j|/t)\le\sum_j(|w_j|-y_j)\le0.1m .
$$
Indeed $y_j=|w_j||\ell_j|/t$. Since $|\ell_j|\le1+y_j$, this yields $\sum y_j^2\ge0.8mt-m$. Consequently $D_0\ge0.8mt-2m\ge0.6mt$, giving $\epsilon\le0.002$ and $D_0\ge0.3Q$. Losing one term costs at most $t^2$, so $D'_0\ge Q/4$. Equation (1) bounds both products by $\exp(1-v^2/[8(1+\epsilon v)])$. For $v\ge12$ this is at most $\exp(1-1.4v)$, whose integral times $(1+v)$ over that tail is below $0.00001$.

## 4. A shifted estimate for the integrated error

Define
$$
 a_j=\ell_j/\sqrt Q,\quad A=\Lambda/\sqrt Q,\quad \alpha=\Re A,\quad B=\sum_j a_j^2,\quad
 \eta=\sum_j(\Im a_j)^2,\quad H=Q^{-1/2}+\epsilon .
$$
Then $\sum|a_j|^2=1$, $|B|\le1$ and $\Re B=1-2\eta$. Moreover $\eta\le2H\alpha$, because $(\Im x_j)^2=(y_j-\Re x_j)(y_j+\Re x_j)\le 2(1+t)(y_j-\Re x_j)$ and $D_1\le \Re\Lambda$.

For $\epsilon v<1$ the convergent logarithm series gives
$$
 R(v/\sqrt Q)=\exp(-Av-Bv^2/2+E(v)),\qquad
 |E(v)|\le \frac{\epsilon v^3}{3(1-\epsilon v)}.
$$
Therefore
$$
 |R|\le \exp(-v^2/2-\alpha v(1-2Hv)+|E(v)|),\qquad
 \left|\sum_j a_j^2 R_j-BR\right|\le |R|\frac{\epsilon v}{1-\epsilon v}. \tag{2}
$$
The second inequality comes from dividing out a factor. Adding $B\sqrt Q I$ to the integrated derivative identity gives
$$
 (\Lambda+B\sqrt Q)I=1-R(1)+
 \int_0^{\sqrt Q}\left(BR-v\sum_j a_j^2 R_j\right)\,dv , \tag{3}
$$
where the products are evaluated at $s=v/\sqrt Q$. The error integrand thus has modulus at most
$$
 \left(|1-v|+v\frac{\epsilon v}{1-\epsilon v}\right)|R|
$$
whenever $\epsilon v<1$. For later use,
$$
 \int_0^\infty |1-v|e^{-v^2/2}\,dv
 =2\int_0^1 e^{-v^2/2}\,dv+2e^{-1/2}-1-\sqrt{\pi/2}<0.70 .
$$
Use $e^{-v^2/2}\le1-v^2/2+v^4/8$ on the unit interval.

**Large targets.** If $t\ge10$, Section 3 gives $H<0.003$. Up to $v=12$, the logarithmic error is at most $0.009v^2$ and $\epsilon v/(1-\epsilon v)<0.025$. Thus the absolute error integral on this part is at most
$$
 \int_0^\infty (|1-v|+0.025v)e^{-0.49v^2}\,dv<0.77.
$$
Indeed replacing $|1-v|$ by $1+v$ in the difference between the two Gaussian weights costs at most
$\sqrt{\pi/2}((0.98)^{-1/2}-1)+(0.98)^{-1}-1<0.034$.
The tail costs less than $0.00001$ by Section 3. This gives $|(\Lambda+B\sqrt Q)I|>0.22$, impossible since $\sqrt Q\le\sqrt{2mt}<n$ and $3e^{1-t}<0.001$.

**Short normalized segment.** Take $t\le10$ with $q=\sqrt Q<640$. Then $t=\epsilon q<8\cdot10^{-8}$. On $0\le v\le q$ we have $|E(v)|<0.011$ and $\epsilon v/(1-\epsilon v)<10^{-7}$. For $v\le0.49q$ use $2Hv\le0.98(1+t)<1$. The absolute error in (3) over this part is bounded by $e^{0.011}(0.70+10^{-7})<0.71$.

On the rest put $s=v/q$. We have $\log|R(1)|<-24$ since $3e^{24}<\sqrt n$. No factor vanishes because $t<1$. Eliminating $\Re B$ between the expansions at $v$ and $q$ gives
$$
 \log|R(s)|=-\alpha v(1-s)+s^2\log|R(1)|+\Re(E(v)-s^2 E(q)).
$$

If $\alpha\ge q/8$, the right side is at most $-5.7-0.06q^2(1-s)$. The modulus of the error integrand in (3) is at most $(1+q)|R|$. Integration in $s$ bounds the remaining contribution by
$$
 e^{-5.7}q(1+q)\min\{1,1/(0.06q^2)\}<0.12 .
$$
Indeed the factor multiplying the exponential is at most two for $q\le1$ and at most $2/0.06$ otherwise.

If $\alpha<q/8$, the inequality $\eta\le2H\alpha$ implies $\Re B>0.499$. Also $24<-\log|R(1)|\le5q^2/8+0.011$, so $0.49q>3$. On this part $|1-v|+10^{-7}v\le v$ since $v\le640$. We can use the original expansion to bound the remaining contribution by
$$
 e^{0.011}\int_3^\infty v e^{-0.249v^2}\,dv
 =\frac{e^{0.011-9\cdot0.249}}{0.498}<0.23.
$$
In either case (3) forces $|(\Lambda+B\sqrt Q)I|>0.05$. This contradicts $|\Lambda|+\sqrt Q\le2nt$ and $n|I|\le e$.

**Long normalized segment.** For $t\le10$, $\sqrt Q\ge640$ we have $H\le1/600$. On $0\le v\le100$, (2) bounds $|R|$ by $1.002\exp(-v^2/2-2\alpha v/3)$ and $\epsilon v/(1-\epsilon v)<10^{-6}$.

If $\alpha\le10$, then $D_1\le10\sqrt Q<Q/4$ and the tail from Section 3 covers the full remaining interval. The absolute integral in (3) is less than $0.71$. Hence $|(\Lambda+B\sqrt Q)I|>0.28$, whereas
$$
 |(\Lambda+B\sqrt Q)I|\le
 \frac{(\alpha+1)\sqrt Q+\sqrt{mQ\eta}}{nt}
 \le \frac{11}{\sqrt n}+\sqrt{20/600}<0.19.
$$

For $\alpha>10$ use the unshifted identity
$$
 1-\Lambda I=R(1)+\int_0^{\sqrt Q}v\sum_j a_j^2 R_j\,dv .
$$
By (2) the integral up to 100 has modulus at most $1.003(3/20)^2<0.023$. With the full tail estimate this gives $|\Lambda I|>0.97$. Only the second half of the segment in the case $D_1>Q/4$ requires a further estimate.

## 5. The second half of the segment and near equality

There remains the endpoint $s\ge1/2$ for $t\le10$ with $D_1>Q/4$. In this case $\alpha>\sqrt Q/4>10$. After one deletion $D_1'\ge Q/5$, since the loss is at most $2(1+t)$. Set $u=Q(1-s)$. The absolute integrand for the unshifted error, expressed in $du$, is
$$
 \frac{|R'(s)+\Lambda R(s)|}{Q}\le\max_j |R_j(s)| .
$$
By (1) the majorant is $\exp(1-u/1500)$, and for $t\le0.01$ it is $\exp(1-u/11)$.

If $t\le0.01$, use $t\sqrt n\ge\sqrt Q\ge640$. Integrate the sharper majorant from $65$ to infinity to get less than $0.09$. For $0\le u\le65$,
$$
 t(1-s)\sqrt n\le65\frac{n(1+t)^2}{m t\sqrt n}<0.104 .
$$
The Cauchy bounds in Section 1 yield $|R'|\le8t$ and $|R|\le4/\sqrt n$. This part costs at most $65\cdot5\, t\sqrt n/Q<0.52$. Together with Section 4 this implies $|\Lambda I|>0.35$, contradicting $|\Lambda I|\le te^{1-t}\le0.01e$. In the earlier cases where the full tail estimate held, the stronger lower bound $0.97$ also excludes this small range.

For $0.01\le t\le10$ integrate $\exp(1-u/1500)$ from $10^5$ to infinity for a bound less than $10^{-20}$. On the interval up to $10^5$ use $t\sqrt n/Q\le n(t+2+1/t)/(m\sqrt n)<104/\sqrt n$, since the convex function $t+2+1/t$ is at most $102.01$ at both endpoints. The Cauchy bounds therefore apply at $t(1-s)\sqrt n<0.104$ and this part costs at most $10^5\cdot 5\cdot104/\sqrt n<0.001$. Thus in every remaining case
$$
 |\Lambda I|>0.97 .
$$

Let $\mathbb E$ denote the uniform average over the critical points, $\mu=\mathbb E\ell_j$, $U=\mathbb E|\ell_j-\mu|^2$ and $D=U/t^2$. Then
$$
 0.97<|\Lambda I|\le e^{-V}|\mu|/t\le e^{-V}\sqrt{1-D}.
$$
Consequently $V<0.04$, $D<0.06$ and $|\mu|>0.97t$. Each root modulus lies strictly between $0.7$ and $1.4$ by applying the inequality $r-1-\log r<0.04$ to it. Taylor's theorem gives $\sum_i(|z_i|-1)^2\le4V$. Since $\sum_i\nu_i=0$, we get $|\mathbb Ew_j|^2\le4V/n$. Also
$$
 \left|w_j-\left(t-\frac{t}{\mu}\right)\right|=
 \frac{|t-w_j|}{|\mu|}|\ell_j-\mu|.
$$
The compression identity gives $|w_j|\le1.4$, so comparison of the variance with the mean square distance to $t-t/\mu$ gives
$$
 \mathbb E|x_j|^2\le\mathbb E|w_j|^2
 \le 9D+4V/n=:M<0.55.
$$

Put $f(s)=1-\mu s$. Differentiate and use $R_i-R_j=s(\ell_i-\ell_j)R_{ij}$ to obtain
$$
 (Rf)'=-n\mu R-\frac{s}{m}\sum_{i<j}(\ell_i-\ell_j)^2 R_{ij}.
$$
Indeed the difference from the first term is $\sum_i(\mu-\ell_i)R_i$, which gives the pair sum. After omitting two indices the mean of the remaining $y_j$ is at most $m\sqrt{M}/(m-2)<0.8$. Thus $|R_{ij}|\le \exp(-(m-2)s/5)$. The endpoint product is bounded by $M^{m/2}$ and $|1-\mu|\le\sqrt M$. The sum of squared pairwise distances of the $\ell_i$ is $m^2 U$. Integrate to get
$$
 1\le e^{-V}\sqrt{1-D}+M^{m/2}+\frac{25mU}{(m-2)^2}.
$$
The first term is at most $1-(V+D)/4$, using $e^{-V}\le1-V/2$ here and $\sqrt{1-D}\le1-D/2$. The other two sum to at most
$$
 0.55^{m/2-1}(9D+4V/n)+100D/m < (V+D)/4
$$
when $V+D>0$. If $V=D=0$, the critical points coincide and their mean is zero, while $t=1$. Both outcomes contradict a violation.

## 6. Targets on the linear scale

It remains to consider $c=t/n\ge 2\cdot10^{-6}$. Let $K=510000$. If $t\ge3n/4$, put $E=n-t$. If $E=0$, the other roots vanish and a critical point is at distance one. If $E>0$, then on $|z-t|=1$ the function
$$
 z(z-t)P'(z)/P(z)=nz-mt+(z-t)\sum_{i>1}z_i/(z-z_i)
$$
has linear term of modulus at least $n-t=E$ and remainder of modulus at most $E/(t-1-E)<E$. The singularity at $t$ is removable with value $t$ and the linear term has a zero inside the circle. Rouché's theorem gives a critical point at distance less than one. Thus assume $c<3/4$.

Set $W=2\cdot10^8$. Call an index exceptional if $|t-w_j|\le W$, and let $k$ count these indices. By Section 1, $k(t-W)\le m$, so $k\le K$ and $kc\le1+\delta$, where $\delta=KW/n$. For the other indices $y_j\le |w_j|/W$, so their sum is at most $n/W$. Put
$$
 G(u)=\prod_{j\ {\rm exceptional}}(1+q_j u),\qquad
 q_j=-\ell_j/n,\qquad L=\int_0^\infty e^{-u}G(u)\,du .
$$
Each $|q_j|\le c$. We first prove
$$
 |nI-L|<0.0054 . \tag{4}
$$

Write $S(u)$ for the product over the other indices at $s=u/n$. Let $\gamma=5.1\cdot10^{-9}$. Replace the factors of $S$ one at a time by $e^{-u/n}$, padding the initial product with $k+1$ factors equal to one so that there are $n$ factors in total. For $0\le u\le n$ the nontrivial replacements cost at most $uy_j/n+u^2/(2n^2)$ each. The padded replacements cost at most $u/n$. In any product of the other factors, $|1-s+sx_j|\le e^{-s+sy_j}$, and the loss in the coefficient of $s$ is bounded by $k+2+n/W\le\gamma n$. Hence
$$
 |S(u)-e^{-u}|\le e^{-(1-\gamma)u}\left(\gamma u+\frac{u^2}{2n}\right).
$$

For $k\ge1$ define $d_j=k!/((k-j)!k^j)$ for $0\le j\le k$, and set $d_{k+1}=0$. The identity $j d_j=k(d_j-d_{j+1})$ yields $\sum_{j=0}^k j d_j=k$. Thus $\sum(j+1)d_j\le2k+1$. For $r=1,2$ the factorial integral gives
$$
 \int_0^\infty u^r e^{-(1-\gamma)u}(1+cu)^k\,du
 =\sum_{j=0}^k d_j(kc)^j\frac{(j+r)!}{j!}(1-\gamma)^{-j-r-1}.
$$
Here $(kc)^j(1-\gamma)^{-j-r-1}\le\exp(K\delta+2(K+3)\gamma)<1.02$. The two moments are therefore at most $1.02(2K+1)$ and $1.02(K+2)(2K+1)$, respectively. These bounds hold directly at $k=0$. Since $nI=\int_0^n S(u)G(u)\,du$ and $|G(u)|\le(1+cu)^k$, using $u/n\ge1$ on the remaining tail bounds the total error by
$$
 1.02(2K+1)\left(\gamma+1/n+(K+2)/(2n)\right)<0.0054 .
$$
This proves (4).

If $k=0$, then $L=1$. If $k=1$, then $|L|=|1+q_1|>1/4$ after numbering that factor first. For $k\ge2$ the integral $L$ is a symmetric multiaffine function of the $q_j$. By the Grace-Walsh-Szegő theorem, it takes the same value on a constant tuple $q$ with $|q|\le c$. For completeness, subtract the given value from the multiaffine polynomial. If the resulting diagonal were zero-free on $|z|\le c$, it would be zero-free on a larger open disk $|z|<R$. Fixing a variable to $q_j$ changes the current diagonal $g$ with $d$ variables left to $g+(q_j-z)g'/d$. The ratio to $g$ is the average of $1+(q_j-z)/(z-\xi)$ over its zeros $\xi$, padding with ones up to $d$. The reciprocals $v=1/(z-\xi)$ and zero are in the convex closed disk $|1-zv|\ge R|v|$. Its image under $1+(q_j-z)v$ omits zero since $|q_j|<R$. Thus the new diagonal remains zero-free. Continuing would give a nonzero final value, a contradiction. For this principle see also [Choe, Oxley, Sokal and Wagner](https://arxiv.org/pdf/math/0202034#page=16).

Write $z=kq$. Expanding the diagonal integral gives
$$
 L=D_k(z),\qquad D_k(z)=\sum_{j=0}^k d_jz^j,\qquad |z|\le1+\delta .
$$

**Uniform disk estimate.** For all $k\ge2$ we claim $|D_k(z)|\ge1/64$ on $|z|\le1$. Put $p_{u+1}=u d_u/k$ for $1\le u\le k$, with all other $p_j$ zero. These weights sum to one, and
$$
 (1-z)D_k(z)=1-\sum_j p_j z^j .
$$
The real part on the right is positive for $|z|<1$. On the circle it can vanish only at $z=1$, since $p_2,p_3>0$. There $D_k(1)>0$. The minimum modulus principle reduces the proof to $|z|=1$.

Let $\rho=|1-z|$. For $a=\lfloor\sqrt k\rfloor$, the product formula gives $d_j\ge1-j(j-1)/(2k)$ for $0\le j\le a$. Thus $D_k(1)\ge(a+1)(1-a(a-1)/(6k))\ge5\sqrt k/6$. If $\rho\le0.8/\sqrt k$, then $|D_k(z)-D_k(1)|\le k\rho$ by the first moment of $d_j$. Hence $|D_k(z)|\ge\sqrt k/30>1/64$.

The weights $p_j$ are unimodal since $p_{u+2}/p_{u+1}=(1+1/u)(1-u/k)$ decreases for $1\le u<k$. Write $M_*=\max p_j$. For each integer $r\ge1$,
$$
 \sum_j\min(p_j,p_{j+r})\ge 1-rM_* .
$$
Indeed the sum over all integers of the absolute first differences is $2M_*$. The triangle inequality for the shift by $r$ and the identity for the minimum give the bound. Pairing terms now gives
$$
 \rho|D_k(z)|\ge\frac12\sum_j p_j|1-z^j|^2
 \ge\frac{1-rM_*}{8}|1-z^r|^2 . \tag{5}
$$
To see the last step, sum $|1-z^j|^2+|1-z^{j+r}|^2\ge|1-z^r|^2/2$ with the overlap weights. Each weighted cost on the left of this pair estimate is counted at most twice in the sum.

We have $M_*\le1/2$. For $u=1$ use $1/k$. For $u\ge2$, $d_u\le\exp(-u(u-1)/(2k))\le\exp(-u^2/(4k))$ gives $p_{u+1}\le\sqrt{2/(ek)}$ by maximization. This suffices for $k\ge3$, and the two weights at $k=2$ are equal. Thus for $\rho\ge0.35$, taking $r=1$ gives $|D_k(z)|\ge \rho/16>1/64$.

In the remaining range $0.8/\sqrt k<\rho<0.35$, we have $k\ge6$ and $M_*\le5/(6\sqrt k)$. For $u\le2$ use $2/k$. For $u\ge3$ use $d_u\le\exp(-u^2/(3k))$ and maximize to obtain $\sqrt{3/(2ek)}$ as a bound for $p_{u+1}$. Choose $r=\lfloor0.7/\rho\rfloor$. Then $7/15\le r\rho\le0.7$, because $\lfloor x\rfloor\ge 2x/3$ for $x\ge2$. Also $r\le7\sqrt k/8$, so $1-rM_*\ge13/48$. Write $z=e^{i\theta}$ with $|\theta|\le\pi$. Since $\rho\le|\theta|\le\pi \rho/2$, we have $r|\theta|/2\le0.7\pi/4\le0.55$. Using $\sin v\ge v-v^3/6$ there gives $|1-z^r|\ge0.94 r\rho$. Consequently (5) gives
$$
 |D_k(z)|\ge\frac{13(0.94\cdot7/15)^2}{48\cdot8\cdot0.35}>\frac1{64}.
$$

Finally, on $|z|\le1+\delta$ we have $|D_k'(z)|\le k e^{K\delta}$, again by $\sum j d_j=k$. Projection to the unit disk costs at most $1.02K\delta<0.0054$. Thus $|L|\ge1/64-0.0054$ for $k\ge2$, and the same bound holds in the first two cases. But (4) and $n|I|\le e^{1-t}<0.001$ imply $|L|<0.0064$. This contradiction proves the proposition.

## 7. Checking the constants

All terminating decimals denote exact rationals. The accompanying programs verify the scalar comparisons in the proof. For example, the Gaussian comparisons in Section 4 use $25/8<\pi<22/7$ and
$$
 2(1-1/6+1/40)+2e^{-1/2}-1-5/4<0.70,\qquad
 (0.98)^{-1/2}<1.0102 .
$$
For Section 5 the endpoint contributions follow from
$$
 11e^{1-65/11}<0.09,\qquad 1500e^{1-10^5/1500}<10^{-20}.
$$
The estimates on root moduli follow from $0.7e^{0.34}<1$ and $1.4e^{-0.36}<1$. In Section 6 the errors are largest at $n=10^{22}$. We use $e>8/3$ in the weight bounds. The moment error and the radial change are each below $0.0054$.

**Python.** The [rational check](verify.py) halves the absolute argument until it is at most $1/2$. It sums the exponential series through degree 16 and bounds the omitted tail by twice its first term. Repeated squaring restores the original scale. Negative arguments use reciprocals of lower bounds. The [expected output](python.txt) gives the numbers of comparisons in six groups.

**Node.js.** The [integer check](verify.cjs) sums the series through degree 480 on $[0,100]$ using a unit of $10^{-64}$. Each successive term rounds down for the lower estimate and up for the upper estimate. The ratio of successive terms beyond degree 480 is less than $1/2$, so adding another copy of the last term to the upper sum covers the entire tail. The [expected output](node.txt) lists the group counts for this calculation.

These scalar computations do not enumerate degrees. The proof of the analytic reductions, compression estimate and polynomial identities appears in Sections 1 through 6.
