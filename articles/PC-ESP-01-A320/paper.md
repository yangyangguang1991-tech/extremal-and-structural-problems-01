# Edgewise asymptotics of orientation gaps and the leading term on a three-vertex chain

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A320

We express the first orientation difference on a radial Gaussian tree as a sum of integrals over edges. The remainder keeps the factors from weak edges. On a three-vertex chain of half-mass events the integrals have a closed form, which we test with an independent probability mixture.

[Heilman, Conjecture 2](https://arxiv.org/pdf/1511.00382#page=4) asks for a minimum with the first event symmetric. The second event must also be symmetric when the correlation is negative. [Neeman, Theorem 1.4](https://arxiv.org/pdf/1307.8082#page=2) gives a parallel half-space upper bound for several unrestricted events with nonnegative correlations. Here the comparison events are radial, and the dependence has a tree structure.

We include the bounds of [companion note PC-ESP-01-A318](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A318/paper.md) before deriving the edge integral. The final sections contain the two-radius estimates of [companion note PC-ESP-01-A310](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A310/paper.md) and [companion note PC-ESP-01-A311](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A311/paper.md).

## The tree law

Choose a root of a finite tree $T=(V,E)$ and place a standard Gaussian vector of dimension $d$ there. Along an edge $e=uv$ from parent $u$ to child $v$ set

$$
               X_v=\rho_e X_u+\sqrt{1-\rho_e^2}\, Z_e,\qquad
               s_e=\rho_e^2<1 ,
$$

with independent standard Gaussian innovations independent of the root. The correlation of any two corresponding coordinates is the product along their path. Thus the law does not depend on the root. Reflections of all vectors on one side of a cut change only the sign of the cut correlation, with no change in radii. A zero edge separates independent components.

Let $A_v$ have marginal mass $a_v\in(0,1)$ and let $J$ be the probability all events occur. Write $E_+(a)$ and $E_-(a)$ for the centered exterior and interior of mass $a$, and $J_+,J_-$ for the probabilities when every vertex uses the indicated orientation. We assume

$$
                 b_e=1-a_u-a_v\ge0\qquad(e=uv\in E).
$$

This condition only involves adjacent masses. Let $I_a=(1-a,1)$ in the lower marginal quantile coordinate of a radius. In these coordinates the edge operators $P_e$ are conditional averages with symmetric strictly positive density. They preserve increasing functions. For $s_e>0$ they carry every bounded increasing nonconstant function to a continuous strictly increasing one on the open interval, by the strict tail derivative and level integration. Continuity follows also from local dominated convergence for the conditional density. We use increasing in the weak sense unless strictness is specified. Recursive integration from the leaves gives the Markov factorization on the quantile coordinates themselves, since averaging a radial function depends only on the parent radius.

## Size of the orientation gap

Fix the tree and $0<\varepsilon<1/2$, $0<s_0<1$. Let $a_v\in[\varepsilon,1-\varepsilon]$ and $0\le s_e\le s_0$. Use unordered pairs of distinct adjacent edges in the second sum below. Put

$$
 W(s)=\sum_e s_e b_e+\sum_{e\sim f}s_es_f,\qquad
                    J_+-J_-\asymp_{T,\varepsilon,s_0} W(s)/\sqrt d .
$$

The comparison holds in all integer dimensions $d\ge1$ without restrictions on the relative strengths of edges. In particular a chain of three vertices with endpoint volumes $a$ and middle volume $1-a$ has gap of order $s_1s_2/\sqrt d$. When the positive edges form a matching and their endpoint volumes are complementary, the gap vanishes exactly by independence and the pair comparison.

## Lower bound by changing one edge at a time

Use upper quantile intervals at every vertex. For an edge choose either $P_e$ or its reflected kernel $\widetilde P_e=R P_e R$, where $Rf(u)=f(1-u)$. Both preserve constants and monotonicity. With all reflected kernels the probability is $J_-$ by reflecting every coordinate. Replace kernels one by one by $P_e$ to reach $J_+$. At edge $e=uv$ the increment is

$$
                \langle F,(P_e-\widetilde P_e)G\rangle ,
$$

where $F,G$ are the probabilities on the two sides of the cut given the endpoint quantiles, including their own upper interval indicators. The other kernels may be mixed. By the recursion each side probability is its endpoint indicator times the product of the averaged child probabilities. Thus both functions are increasing, with positive supports the full endpoint intervals. Integrating over level sets expresses the increment as the integral of the two-tail gap for masses $c\le a_u,r\le a_v$. Every layer contributes nonnegatively. On compact interior ranges of $c,r$ that gap is comparable to $s_e(1-c-r)/\sqrt d$ by the orientation estimate proved in the two-radius calculation.

We use two further facts from that calculation. On the square of a fixed compact interior interval the two transition densities have a uniform positive lower bound. For an upper interval of mass there, the increment of either conditional average across two points there is at least a positive constant times $s_e$ times their separation. For the reflected kernel use the corresponding lower tail. These statements include zero strength with the derivative bound then zero.

Every product of child averages is bounded below uniformly on any fixed interior compact interval. Restrict all descendant quantiles in the integrations to $[1-\varepsilon/2,1-\varepsilon/4]$, inside all the upper intervals, and use the kernel lower bound on a compact interval enlarged to contain it. The tree is fixed. By monotonicity the lower bound at the threshold persists on its entire upper interval. Thus both $F,G$ have a range of low levels of uniformly positive length giving the full endpoint sets. This gives a lower bound $c_1s_e b_e/\sqrt d$ for the increment.

Suppose another edge $f=uw$ is present. On $[1-2a_u/3,1-a_u/3]$ the average from that child increases by at least $c_2s_f$. Indeed the child function minus a fixed small positive constant times its own upper interval indicator is still increasing by the preceding lower bound. Use the slope estimate on this subtracted interval term. All other factors are increasing and uniformly positive there. Hence $F$ increases by at least $c_3s_f$. Those levels have masses between $a_u/3$ and $2a_u/3$, so their sum with the full opposite mass $a_v$ stays below one by at least $\varepsilon/3$. The corresponding layers give a lower bound $c_4s_e s_f/\sqrt d$. Apply the same reasoning at the other endpoint. The maximum of these lower bounds controls their sum up to a tree-dependent factor. Summing over the changed edges gives the lower bound.

## A smooth integral for all the vertices

Write $m=|V|$, $h=h_d=(2d)^{-1/2}$ and $Y_v=(|X_v|^2-d)/\sqrt{2d}$. Take nonnegative edge correlations by reflection. For the one-coordinate covariance matrix $\Sigma(s)$ all eigenvalues lie in a fixed positive compact interval. Indeed the innovation transformation is nonsingular everywhere on the compact parameter set. With $\Xi=\operatorname{diag}(\xi_v)$ the joint characteristic function of the $Y_v$ is, by the Gaussian integral in each independent coordinate,

$$
       \phi(h,s,\xi)=
       \exp\left(\frac{-ih\sum_v\xi_v-\tfrac12\log Q}{2h^2}\right),
       \qquad Q=\det(I-2ih\Sigma(s)\Xi).
$$

Continue the logarithm from zero. Although entries of $\Sigma$ involve $\sqrt{s_e}$, $Q$ is polynomial in the $s_e$. Each permutation term on a principal subset uses equally many paths across any cut in either direction, hence only even powers. At zero scale the exponent tends to $-\tfrac12\sum_{uv}\Sigma_{uv}^2\xi_u\xi_v$ by the log determinant expansion. The limit is the scalar standard Gaussian tree with correlations $s_e$. Negative scale reflects all coordinates.

For real $h$, the eigenvalues $\lambda_j$ of $\Sigma^{1/2}\Xi\Sigma^{1/2}$ are real with $\sum_j\lambda_j^2\ge c|\xi|^2$ by the uniform lower singular value bound. Thus

$$
 |Q|^2=\prod_j(1+4h^2\lambda_j^2)\ge1+c' h^2|\xi|^2,\qquad
 |\phi|\le(1+c'h^2|\xi|^2)^{-1/(8h^2)} .
$$

As $\log(1+x)/x$ decreases, the latter has any prescribed integrable power decay after restricting $|h|$ sufficiently. Taylor's integral remainder for $\log Q$ in $h$ beyond the linear term cancels the denominator $h^2$. Its integrand uses only derivatives of the polynomial $Q$ and reciprocal powers of $Q$ at intermediate real scales. Since $|Q|\ge1$, all required fixed orders of mixed derivatives of the exponent in $s,h,\xi$ have polynomial growth, also at zero edge strengths by one-sided continuation. Choose the decay first to dominate those polynomials and all prescribed additional weights. Fourier inversion and integration by parts give the corresponding spatial derivatives and any required finite order of integrable spatial decay uniformly.

Use the same construction for marginals. On compact interior volume ranges the upper quantiles $q_h(a_v)$ are smooth to the required order near $h=0$ by the implicit function theorem and positivity of the limiting normal density at the quantiles. Let $B(h,s)$ be the integral of the inverted joint density above these thresholds. For scales between actual dimensions this can be read simply as a smooth integral, with no positivity assumption on its integrand. Differentiating including the moving faces is justified by the spatial estimates. We have $J_+=B(h_d,s)$, $J_-=B(-h_d,s)$ for all sufficiently large $d$. In particular $D(s)=J_+-J_-$ satisfies for any fixed multi-index $\alpha$

$$
           \sup_{[0,s_0]^E}|\partial_s^\alpha D(s)|
                                    \le C_\alpha/\sqrt d .
$$

For the remaining finitely many $d$ use the original joint Gaussian integrals, real analytic in the edge correlations on the open cube by local Gaussian domination, also for a small complex neighborhood of each real parameter point. Reflection across a cut gives evenness in each correlation. Thus they are smooth in $s_e$ down to zero. The bounds on compact parameter sets are uniform in the events since the dominating density derivatives are integrable.

## Upper bound using subsets of edges

For $H\subseteq E$ let $s_H$ agree with $s$ on $H$ and vanish elsewhere. For $F\subseteq E$ use

$$
      \Delta_F D=\sum_{H\subseteq F}(-1)^{|F|-|H|}D(s_H).
$$

By inversion $D(s)=\sum_F\Delta_F D$ and the empty term is zero. When $F$ contains adjacent edges $e,f$, integrating a derivative in each selected parameter gives

$$
          |\Delta_F D|\le C d^{-1/2}\prod_{g\in F}s_g
                             \le C d^{-1/2}s_es_f .
$$

For a matching, every subset score factors into pair probabilities and isolated masses. Telescoping the difference of the two products at each subset and using the compact-volume pair estimate gives $|D(s_H)|\le C d^{-1/2}\sum_{e\in H}s_e b_e$. Summing over finitely many subsets gives the upper bound. This argument avoids any need for a uniform volume estimate on arbitrarily small level sets in the lower-bound proof.

## An edge integral for the leading term

Let $h=(2d)^{-1/2}$ and $x_v=\Phi^{-1}(1-a_v)$ for the standard normal distribution function $\Phi$. On the scalar limiting Gaussian tree with edge correlations $s_e$, cut $e=uv$ and let $F_{u|e}(x)$ be the conditional probability of all events on the $u$ side exceeding their thresholds given the value $x$ at $u$. Include the endpoint event using its right-continuous representative. This is increasing with Stieltjes measure supported on $[x_u,\infty)$. Define $F_{v|e}$ similarly and write $g_s$ for the standard bivariate normal density with correlation $s$. Then

$$
 \begin{aligned}
 J_+-J_-={}&\frac{4h}3\sum_{e=uv}
       \frac{s_e(1-s_e)}{1+s_e}
       \int (x+y)g_{s_e}(x,y)\,dF_{u|e}(x)\,dF_{v|e}(y)\\
      &+O_{T,\varepsilon,s_0}(h^3 W(s)).
 \end{aligned}
$$

Each integral is nonnegative since $x_u+x_v\ge0$. The two-sided gap estimate gives a uniform relative error $O(1/d)$ when $W>0$. At $W=0$ there is exact equality.

To prove the expansion let $p_h$ be the density in the smooth integral above and $p_{e,h},p_{v,h}$ its edge and vertex marginals. At the actual scales $h_d$ and their negatives, the tree law gives on the interior of its support

$$
                p_h=\prod_e p_{e,h}\prod_v p_{v,h}^{1-\deg(v)} .
$$

Every fixed point is interior at all sufficiently small such scales. Differentiation at zero is valid by taking difference quotients on this sequence, using the smooth extension on each side. At zero the ordinary Gaussian tree has the same factorization and strictly positive density.

The velocity of an upper quantile with limiting value $x$ is $k(x)=2(x^2-1)/3$ by the marginal calculation below. For each of these densities define

$$
             \dot p^{\,c}=\partial_h p_h|_0+
                            \sum_j\partial_j(k(x_j)p_0) .
$$

Integrating this expression over fixed upper rectangles gives the derivative with moving thresholds, since the divergences contribute the negative lower-face terms. For one vertex $\dot p^{\,c}=0$, as its integral on every ray vanishes. Differentiate the log factorization in $h$ and in space. Each $k'$ term has total weight $\deg(v)+1-\deg(v)=1$, so

$$
               \dot p^{\,c}=p_0\sum_e\frac{\dot p_e^{\,c}}{p_{e,0}} .
$$

By the first coefficient in the two-radius expansion, the integral of $\dot p_e^{\,c}$ on $(x,\infty)\times(y,\infty)$ is

$$
             \tfrac23\frac{s_e(1-s_e)}{1+s_e}(x+y)g_{s_e}(x,y).
$$

Condition on each edge in the preceding sum. The integral becomes that of $\dot p_e^{\,c}$ against $F_{u|e}F_{v|e}$. Write both functions as integrals of rays against their Stieltjes measures. Fubini applies since the derivative is polynomial times a Gaussian density. This yields the claimed edge contributions, doubled because the gap compares opposite scales.

## Retaining all small factors in the remainder

Taylor expansion of the smooth integral, subtracting the reflected value and twice the linear term, gives a remainder $O(h^3)$ with every mixed derivative using each edge variable at most once. Use the subset differences above on the remainder. For subsets containing adjacent edges, integration gives $O(h^3\prod_{e\in F}s_e)$. For a matching and each of its subsets, the probability factors into edge probabilities and isolated masses. Telescope the difference of the two products. Each changed factor is an odd difference $h c_e+O(h^3s_e b_e)$ with $|c_e|\le C s_e b_e$ by the two-radius expansion. Take the odd part of this telescoping identity by antisymmetrizing in $h$. Only the even part of the remaining product multiplies each odd difference, and it equals its value at zero plus $O(h^2)$. Thus the error for that matching is $O(h^3\sum_{e\in F}s_e b_e)$. The sum over the finitely many subsets gives the stated remainder, also when edge strengths vanish at unequal rates.

## Three half-mass vertices

For a chain of length two with squared correlations $r,t$ all thresholds are zero. Cutting the first edge gives a unit atom at zero on its leaf side and the function $1_{\{y\ge0\}}\Phi(\alpha y)$ on the other, where $\alpha=t/\sqrt{1-t^2}$. Its jump term contributes zero since $x+y=0$ at the two atoms. With $\varphi=\Phi'$ the first integral is

$$
 \int_0^\infty y g_r(0,y)\alpha\varphi(\alpha y)\,dy
     =\frac{t\sqrt{(1-r^2)(1-t^2)}}{(2\pi)^{3/2}(1-r^2t^2)} .
$$

Exchange $r,t$ for the second edge. Adding gives

$$
 J_+-J_-=
 \frac{8h}{3(2\pi)^{3/2}}\,\frac{rt}{1+rt}
        \sqrt{\frac{(1-r)(1-t)}{(1+r)(1+t)}}+O(h^3rt).
$$

At fixed dimension there is a separate check. Put $p=d/2$ and let $m,f_p$ be the median and density of the unit-rate gamma law of shape $p$. Let $A=m f_p(m)/\sqrt p$ and $z(x)=(x-p)/\sqrt p$. The first kernel coefficient in each edge strength is the product of the standardized variables, and the upper and lower projections are $A,-A$. The mixed derivative of the gap at zero strengths is thus

$$
 A^2\left(\int_m^\infty z^2 f_p-\int_0^m z^2 f_p\right)
                       =2A^3\frac{m-p+1}{\sqrt p}.
$$

Use $(xf_p)'=(p-x)f_p$ to integrate by parts. At $d=2$ this is $(\log2)^4/4$. As $d\to\infty$, $m=p-1/3+o(1)$ by the quantile expansion at zero, and $A\to1/\sqrt{2\pi}$ by Stirling, giving the same weak-edge coefficient.

## Direct mixture computation for a chain

For positive $r,t$ and integer $p$, condition on the central squared radius divided by two, $X\sim\Gamma(p,1)$. Put $\alpha=r/(1-r)$, $\beta=t/(1-t)$ and $\lambda=1+\alpha+\beta$. Given $X$, take independent Poisson counts $K,L$ of means $\alpha X,\beta X$. The endpoint squared radii divided by two are independent given these latent variables and $X$, with laws $(1-r)\Gamma(p+K,1)$ and $(1-t)\Gamma(p+L,1)$ by the conditional mixture. Integrate out $X$ to find

$$
          \Pr(N=n)=\frac{(p)_n}{n!}\lambda^{-p}
                            ((\lambda-1)/\lambda)^n,\qquad N=K+L.
$$

Given $N=n$, $K$ is binomial with probability $\alpha/(\alpha+\beta)$. Given $K,L$ the middle variable is gamma with shape $p+N$ and rate $\lambda$ by multiplying the Poisson likelihood by the gamma density. Let $S(k,y)=2\Pr(\mathrm{Poisson}(y)<k)-1$, the mean sign of a unit-rate gamma variable of integer shape $k$ relative to $y$. Each unconditional median sign has mean zero. Expanding the products of the three indicators for both orientations therefore gives the gap

$$
           \tfrac14\mathbb E\big[
 S(p+K,m/(1-r))S(p+L,m/(1-t))S(p+N,\lambda m)\big].
$$

For numerical enclosures use integer endpoints with unit $10^{-36}$ and outward rounding. Normalize the negative binomial and Poisson weights at a mode and recurse to both sides. The forward ratios $(p+j)(\lambda-1)/((j+1)\lambda)$ and $y/(j+1)$ are nonincreasing, so after a ratio $u<1$ the right tail is at most the current weight times $u/(1-u)$. Use the first omitted weight times the remaining count on each side of the binomial mode. Bound omitted sign products by one in magnitude. The median is bracketed by bisection using Poisson sums. Integer square roots and Machin's formula with alternating-series bounds enclose the remaining constants.

## Eighteen checks

Run **node 160D-verify.cjs** in the code directory. The arithmetic is shared with **158B-mixture.cjs**, which separately tests pair probabilities. Let $D=J_+-J_-$ and let $R$ be $D$ divided by the leading term in the chain formula. The table gives $l\le10^{13}D\le l+1$ and $m_0\le10^9 R\le m_0+1$.

$$
 \begin{array}{r|rr|rr}
 d&r&t&l&m_0\\ \hline
 2&1/4&1/4&26954251175&902102752\\
 2&1/5&1/2&35729571363&984822164\\
 2&1/2&1/2&69892335159&1238374144\\
 8&1/4&1/4&14932057305&999489832\\
 8&1/5&1/2&18543085977&1022214449\\
 8&1/2&1/2&30415956290&1077838757\\
 32&1/4&1/4&7483528215&1001832528\\
 32&1/5&1/2&9136032381&1007274012\\
 32&1/2&1/2&14382402971&1019327565\\
 128&1/4&1/4&3737075569&1000577203\\
 128&1/5&1/2&4543709720&1001914295\\
 128&1/2&1/2&7088746516&1004804933\\
 512&1/4&1/4&1867743017&1000151616\\
 512&1/5&1/2&2268612353&1000484312\\
 512&1/2&1/2&3531654711&1001199314\\
 2048&1/4&1/4&933765757&1000038359\\
 2048&1/5&1/2&1133894759&1000121432\\
 2048&1/2&1/2&1764240703&1000299705
 \end{array}
$$

All intervals enclose finite probabilities or ratios. The error estimate over trees follows from the analytic argument.

## Two-radius estimates

## The radial law

We allow real $d\ge1$. Put $p=d/2$, $\rho=e^{-\tau}$ for time $\tau>0$, $\Delta=1-\rho^2$, $\beta=\rho/\Delta$. The marginal density of each radius is

$$
 c(r)=\frac{2^{1-p}}{\Gamma(p)}r^{d-1}e^{-r^2/2},\qquad r>0 .
$$

For $d>1$ take $\omega$ with density proportional to $(1-x^2)^{(d-3)/2}$ on $(-1,1)$. At $d=1$ take equal masses at $\pm1$. Define

$$
 \begin{aligned}
 M_j(z)&=\mathbb E[\omega^j e^{z\omega}],\\
 K_j(r,t)&=\Delta^{-p}\exp[-\rho^2(r^2+t^2)/(2\Delta)]M_j(\beta rt),
                       \qquad j=0,1 .
 \end{aligned}
$$

The joint density of radii $R,T$ is $c(r)c(t)K_0(r,t)$. For integer $d$ this follows by polar coordinates for jointly standard Gaussian vectors with cross covariance $\rho I_d$. A negative correlation has the same radial law by reflection.

For all these $d$, beta integration gives $M_0(z)=\sum_{k\ge0}(z^2/4)^k/[k!(p)_k]$, where $(p)_k=\Gamma(p+k)/\Gamma(p)$. In particular $M_0'=M_1$ and $M_1'=M_0-(d-1)M_1/z$. In the conditional density $q_r(t)=c(t)K_0(r,t)$ the series gives a Poisson mixture. Given $R=r$, draw $N$ of mean $\rho^2r^2/(2\Delta)$ from the Poisson law, then $T^2/2$ from the gamma law of shape $p+N$ and scale $\Delta$. This proves normalization. The unconditional Laplace transform of $R^2/2,T^2/2$ is

$$
            (1+u+v+\Delta uv)^{-p} .
$$

Indeed the conditional transform in $v$ is $(1+\Delta v)^{-p}\exp[-\rho^2r^2v/(2(1+\Delta v))]$, then integrate in $r$. This is the classical bivariate gamma law of Kibble. See [LMoudden and Marchand, Example 1.1](https://www.usherbrooke.ca/mathematiques/fileadmin/sites/mathematiques/documents/Recherche/Publications/Rapports_de_recherche/rr171.pdf#page=2) for the earlier work and a joint mixture representation.

## Two differential identities

The series identities yield

$$
 \begin{aligned}
 \partial_r q_r(t)&=-\rho\,\partial_t[c(t)K_1(r,t)],\\
 \partial_\tau q_r(t)&=c(r)^{-1}\partial_r[c(r)\partial_r q_r(t)] .
 \end{aligned}
$$

For the first identity the derivative on the left divided by $c(t)$ is $\beta t K_1-\rho^2r K_0/\Delta$. For the second, both sides divided by $c(t)$ are

$$
 \left(-\frac{d\rho^2}{\Delta}+\frac{\rho^2(r^2+t^2)}{\Delta^2}\right) K_0
           -\frac{\rho(1+\rho^2)rt}{\Delta^2}K_1 .
$$

All differentiations under integrals at positive time are justified locally by polynomial times Gaussian bounds. In particular $M_j$ and its first two derivatives are bounded by $e^{|z|}$ on the real line, and the product of marginal densities times the exponential kernel decays at least as fast as a polynomial times $\exp[-(r^2+t^2)/(2(1+\rho))]$.

## Which pair of tails is larger?

Use $E_+(a)$ for the exterior of marginal mass $a$ and $E_-(a)$ for the interior, with boundary radii $r_\pm(a)$. For $0<a,b<1$ put

$$
 C_\pm(\tau,a,b)=\Pr(R\in E_\pm(a),T\in E_\pm(b)),\qquad
 j_\pm(a)=c(r_\pm(a)).
$$

We claim $j_+(a)<j_-(a)$ for $0<a<1/2$. This follows from the decreasing density in dimension one. Otherwise $r_\pm'=\mp1/j_\pm$ gives

$$
              j_\pm j_\pm''=-1-(d-1)/r_\pm^2 .
$$

The two functions agree at one half and both vanish in the limit at zero. At a nonpositive interior minimum of $j_--j_+$ its second derivative would be negative since $r_-<r_+$ and $j_-\le j_+$. This proves the claim.

Write $U_\pm(r)=\Pr(T\in E_\pm(b)\mid R=r)$. By the first identity,

$$
 U_\pm'(r)=\pm\rho\,c(r_\pm(b))K_1(r,r_\pm(b)).
$$

The kernel $K_1$ is strictly positive for positive arguments by pairing $\omega$ with $-\omega$. The boundary terms at zero and infinity vanish by $M_1(0)=0$ and Gaussian decay. Integrate the second identity in the first radius over the chosen tail. Since $cU_\pm'$ vanishes at both ends, endpoint differentiation and exchangeability give

$$
 \begin{aligned}
 C_{\pm,a}&=U_\pm(r_\pm(a)),\qquad
 C_{\pm,aa}=\mp U_\pm'(r_\pm(a))/j_\pm(a)<0,\\
 C_{\pm,\tau}&=j_\pm(a)^2C_{\pm,aa}=j_\pm(b)^2 C_{\pm,bb},\\
 C_{\pm,ab}&=K_0(r_\pm(a),r_\pm(b))>0 .
 \end{aligned}
$$

In particular each branch has strictly negative second derivative along a line of constant $a+b$.

Let $D=C_+-C_-$ on the closed triangle $a,b\ge0$, $a+b\le1$. The difference vanishes on the axes. On the diagonal edge use exchangeability and

$$
           C_-(\tau,a,b)=a+b-1+C_+(\tau,1-a,1-b) .
$$

At time zero both probabilities tend to $\min(a,b)$ since $\mathbb E[(R^2/2-T^2/2)^2]=2p\Delta$ by the transform. The continuous marginals and the bound $|\delta a|+|\delta b|$ for changes in either probability give continuity on the closed cylinder over any finite time interval.

At every spatial interior point at least one volume is below one half. If it is $a$, then

$$
       D_\tau-j_+(a)^2 D_{aa}
               =(j_+(a)^2-j_-(a)^2) C_{-,aa}>0 .
$$

The same holds with $b$ if that coordinate is smaller than one half. If $D\le0$ somewhere in the interior at positive time, a nonpositive global minimum up to that time occurs at a spatial interior point of positive time. There $D_\tau\le0$ even at the final time by the left derivative, and $D_{aa},D_{bb}\ge0$. Using the smaller coordinate gives a contradiction. Thus

$$
        \operatorname{sgn}(C_+-C_-)=\operatorname{sgn}(1-a-b)
$$

by complementation. For each $0<s<2$ the function $F_s(a)=\max_\pm C_\pm(\tau,a,s-a)$ is given by one smooth branch on the whole open segment $\max(0,s-1)<a<\min(1,s)$. The branches agree there if $s=1$. In all cases $F_s''(a)<0$.

## A smooth extension in the dimension parameter

Use $\Phi,\varphi$ for the standard normal distribution function and density. For $0\le s\le s_0<1$ let $g_s$ be the bivariate normal density with standard marginals and correlation $s$. Write $x=\Phi^{-1}(1-a),y=\Phi^{-1}(1-b)$ and $G_s(a,b)$ for the joint probability above these thresholds. For $h\ne0$ take $p=1/(4h^2)$ and the Kibble pair $G,G'$ with transform $[1+u+v+(1-s)uv]^{-p}$. Put

$$
   Q_h=2h(G-p),\quad Q_h'=2h(G'-p),\quad
   C(h,a,b,s)=\Pr(Q_h>q_h(a),Q_h'>q_h(b)),
$$

where $q_h$ denotes the upper marginal quantile. Take the limiting normal pair at $h=0$. At $h=h_d=(2d)^{-1/2}$ these are the standardized squared Gaussian radii for coordinate correlation of absolute value $\sqrt s$, and at $-h_d$ both are reflected. Thus $C(h_d)$ is the exterior probability and $C(-h_d)$ the interior probability, at fixed volumes.

For real frequencies $u,v$ the log characteristic function is

$$
 D=1-2ih(u+v)-4(1-s)h^2uv,\qquad
 K=\frac{-ih(u+v)-\frac12\log D}{2h^2},
$$

with the logarithm continued from zero. Use the real roots $\alpha,\beta$ of the quadratic with sum $u+v$ and product $(1-s)uv$. Reality follows from $(1-s)(u-v)^2+s(u+v)^2\ge0$. Set $P_j=\alpha^j+\beta^j$. Then

$$
 \begin{aligned}
 K&=-P_2/2-\tfrac{2i}{3}hP_3+h^2P_4+O_{u,v}(h^3),\\
 |D|^2&=(1+4h^2\alpha^2)(1+4h^2\beta^2)
         \ge1+4h^2(1-s_0)(u^2+v^2).
 \end{aligned}
$$

For $|h|\le h_0$ the modulus $|D|^{-1/(4h^2)}$ of the characteristic function is bounded by

$$
           (1+4h_0^2(1-s_0)(u^2+v^2))^{-1/(8h_0^2)}
$$

by monotonicity of $\log(1+x)/x$. Taylor's integral remainder in $h$ after the linear term in $\log D$ cancels $h^{-2}$ in $K$. Its fixed finite derivatives in $h,s,u,v$ have polynomial bounds, since the integrand is rational with denominators powers of $D$ at intermediate scales, where $|D|\ge1$. Thus for any prescribed finite number of derivatives and polynomial weights one can choose $h_0$ small enough for integrability. Fourier inversion and integration by parts in frequency give uniform spatial decay to any prescribed finite order for the required density derivatives. This justifies integrated Taylor expansions and their differentiated forms, including right derivatives at $s=0$. The same proof works for either marginal. On compact volume intervals inside $(0,1)$ the limiting density is bounded away from zero near the quantiles, so the implicit function theorem gives the corresponding quantile derivatives.

## The first coefficient

At zero scale the $h$ derivative of the joint density is

$$
 -\tfrac23(\partial_x^3+\partial_y^3+
               3s\partial_x^2\partial_y+3s\partial_x\partial_y^2)g_s .
$$

The marginal derivative is $-2\varphi'''/3$, so differentiating the upper quantile relation gives $\partial_h q_h(a)|_0=2(x^2-1)/3$. After removing a factor $2/3$, the pure $x$ term in the joint probability, including the moving threshold, is

$$
 \int_y^\infty[\partial_{xx}g_s(x,v)-(x^2-1)g_s(x,v)]\,dv
                     =-sxg_s(x,y)+s\partial_xg_s(x,y).
$$

Use $\partial_x g_s=-xg_s-s\partial_y g_s$ twice. Add the exchanged term and the mixed contribution $-3s(\partial_x+\partial_y)g_s$ to get

$$
       \partial_h C(0,a,b,s)=\tfrac23s\frac{1-s}{1+s}(x+y)g_s(x,y) .
$$

## Size of the orientation difference

For $s=\rho^2\in(0,s_0]$, $s_0<1$, and $a,b\in[\varepsilon,1-\varepsilon]$, $0<\varepsilon<1/2$, let $C_{d,\pm}$ denote the same-direction pair probabilities above, using the exterior for $+$ and the interior for $-$. Uniformly as $d\to\infty$,

$$
 C_{d,+}-C_{d,-}
  =\frac{4h_d}{3}s\frac{1-s}{1+s}(x+y)g_s(x,y)
        +O_{\varepsilon,s_0}(s h_d^3|1-a-b|).
$$

For every $d\ge1$ there are matching upper and lower bounds

$$
      |C_{d,+}-C_{d,-}|\asymp_{\varepsilon,s_0}
            s\,|1-a-b|/\sqrt d .
$$

For the expansion, subtract $2h\partial_h C(0,a,b,s)$ from $C(h)-C(-h)$. Taylor's theorem gives $O(h^3)$ also after one derivative each in $s,b$. The remainder vanishes at $s=0$ by independence and at $b=1-a$ by complementation and exchangeability, since then $x+y=0$. Integrate its mixed derivative from $0$ and $1-a$ to obtain both small factors. The bivariate normal density is bounded below on the compact ranges and $|x+y|\asymp_\varepsilon |1-a-b|$ by the normal quantile derivative. This proves the bounds for large $d$.

## Small correlation at bounded dimension

For fixed $d$ the quotient $(C_{d,+}-C_{d,-})/s$ extends smoothly to $s=0$ with the needed volume derivatives. In the radial kernel use its even series in $\rho$ near zero with the Gaussian bounds on compact correlation intervals. Write $p=d/2$ and let $u_\pm(a)$ be the upper and lower gamma quantiles for shape $p$ with density $f_p$. Set

$$
               T_\pm(a)=u_\pm(a) f_p(u_\pm(a))/\sqrt p .
$$

Expanding $K_0$ at zero gives first coefficient in $s$ equal to the product of the standardized squared radii $(r^2/2-p)/\sqrt p$ and $(t^2/2-p)/\sqrt p$. Integrating by parts gives the tail projections $T_+$ and $-T_-$. Thus $\partial_s C_{d,\pm}|_0=T_\pm(a)T_\pm(b)$.

Let $W=T_+' T_- -T_+ T_-'$. Differentiation gives $T_\pm'=\pm(u_\pm-p)/\sqrt p$, $T_\pm T_\pm''=-u_\pm/p$, and

$$
             pW'=-u_+ T_-/T_++u_- T_+/T_-<0\qquad(0<a<1/2).
$$

Indeed $T_\pm/\sqrt{u_\pm}$ is proportional to $j_\pm$ above. Moreover $W(0+)=0$ as $T_\pm\to0$, $T_-'$ stays bounded, $T_-=O(a)$ and $a u_+\to0$ by integrability of the gamma variable. Hence $R=T_+/T_-$ has strictly negative derivative through half volume and then throughout $(0,1)$ by $R(1-a)=1/R(a)$. The difference of the two products is

$$
              T_-(a)T_-(b)R(a)[R(b)-R(1-a)] .
$$

Dividing by $1-a-b$ gives a strictly positive continuous extension. By compactness the estimates therefore persist for small positive $s$, including across the line $a+b=1$ using the continuous volume derivative.

## The other boundary at bounded dimension

It remains to handle a compact positive time interval $\tau\in[\tau_0,T]$ away from zero, with $\rho=e^{-\tau}$. The upper bound follows from bounded volume derivatives and vanishing difference on the line. For the lower bound use the triangle $a,b\ge\varepsilon/2$, $a+b\le1$ and start at $\tau_0/2$. Write $D=C_{d,+}-C_{d,-}$. On the side $a\le b$ we have

$$
            D_\tau-j_+(a)^2 D_{aa}\ge c(1/2-a)
$$

for some $c>0$. Indeed $-C_{-,aa}$ is uniformly positive there, and $j_-^2-j_+^2$ has a simple zero at one half. To see simplicity, the median radius strictly exceeds the mode $m=\sqrt{d-1}$. This is immediate at $d=1$, and otherwise

$$
 \log\frac{c(m+z)}{c(m-z)}
            =(d-1)\log\frac{m+z}{m-z}-2mz>0\quad (0<z<m)
$$

by the power series, with extra mass to the right. The density derivative is negative at the median and the two quantiles move in opposite directions.

Choose a smooth cutoff $\zeta$ between zero and one, zero at $\varepsilon/2$ and one on $[\varepsilon,1]$. Set $P=(\tau-\tau_0/2)(1-a-b)\zeta(a)\zeta(b)$. For $a\le b$,

$$
               |P_\tau-j_+(a)^2 P_{aa}|\le C(1/2-a) .
$$

Indeed $1-a-b\le2(1/2-a)$ and the spatial derivative terms without this factor occur only at $a\le\varepsilon$. Interchange the variables when $b<a$. The same minimum argument as in the heat comparison gives $D-\delta P\ge0$ for small $\delta>0$ since $P$ vanishes on the spatial and initial boundaries. Restrict to the original volumes and times, then use complements on the other side. This completes the proof for the remaining dimensions. The bounded-dimension argument is uniform also on compact real $d$ intervals in $[1,\infty)$ by continuity of the series, density, quantiles and their derivatives on the indicated compact ranges.

## The two spherical averages

For real $d>1$ let $\omega$ have density proportional to $(1-x^2)^{(d-3)/2}$ on $(-1,1)$, and for $d=1$ put equal masses at $\pm1$. In integer dimension this is the first coordinate of a uniform sphere point by polar integration. Put

$$
 M_j(z)=\mathbb E[\omega^j e^{z\omega}],\quad j=0,1,\qquad
 w(z)=M_1(z)/M_0(z)\qquad(z>0).
$$

Both $\log M_j(e^v)$ are strictly convex in $v$. Their second derivatives are variances of the exponents under the normalized terms of their power series, each with at least two positive terms. We need that $H(v)=-\log w(e^v)$ is positive, strictly decreasing and strictly convex. The ratio is $I_{d/2}(z)/I_{d/2-1}(z)$ by the power series for modified Bessel functions. For context on Riccati comparisons for these ratios see [Segura](https://arxiv.org/abs/2105.02524). Here is a direct proof.

The exponential tilt has mean $0<w<1$ and strictly positive variance $w'$. Beta integration, or direct inspection at $d=1$, gives the even moment ratio $(2j+1)/(2j+d)$ from order $2j$ to $2j+2$. Consequently

$$
 \begin{aligned}
 M_0''+(d-1)M_0'/z&=M_0,\qquad w'=1-w^2-(d-1)w/z,\\
 \eta&=zw'/w,\qquad D=d-1,\qquad \eta+D=z(1/w-w),\\
 L&=z(1/w+w)=\sqrt{4z^2+(\eta+D)^2},\\
 z\eta'&=\eta+D-\eta L .
 \end{aligned}
$$

Near zero the analytic expansion $\eta=1-2z^2/[d(d+2)]+O(z^4)$ gives $\eta'<0$. At a first zero of this derivative differentiation would give $z\eta''=-4z\eta/L<0$, impossible on arrival from negative values. Thus $H'=-\eta(e^v)<0$ and $H''>0$.

## Kernel bounds used in the tree estimates

Use the conditional average $P_{d,s}$ in lower quantile coordinates for the two radii at squared correlation $s$. Let $\Pi_0$ project onto constants and $H_{d,s}=(P_{d,s}-\Pi_0)/s$, using the right derivative for $s=0$. In these coordinates $K_0(r,R)$ is the transition density. For $d=\infty$ use the limiting scalar standard Gaussian variables with correlation $s$.

On any $I=[\alpha,1-\alpha]$ inside $(0,1)$ the kernels of $H_{d,s}$ are uniformly bounded and equicontinuous on $I^2$. The kernel of $P_{d,s}$ is the joint density divided by the product of its marginals at the two quantiles. The Fourier estimates above give local uniform convergence with one $s$ derivative to the normal limit, with marginal densities separated from zero. For fixed finite dimension the radial series in $\rho$ is even and analytic. Subtracting the constant kernel at zero and dividing by $s$ therefore preserves the assertion, by integrating the $s$ derivative.

Write $e_+(b)=1_{\{u>1-b\}}$, $e_-(b)=1_{\{u<b\}}$. The function $H_{d,s}e_\sigma(b)$ is monotone in the same direction as the indicator. Its absolute derivative on $I$ is bounded above and bounded away from zero uniformly for $b$ in the stated volume range. To see this for finite $d,s>0$, use $\rho=\sqrt s$, let $r$ be the radius at $u$ and $R$ the radius of the endpoint at quantile $v$. The absolute derivative from the heat calculation is

$$
        \frac{c(R)}{c(r)} K_0(r,R)\frac{w_d(\rho rR/(1-s))}{\rho},
        \qquad w_d=M_1/M_0 .
$$

The ratios $r/\sqrt d,R/\sqrt d$ are bounded above and below by positive constants by convergence to one on compact quantile ranges. The radius density is the standardized density times $r\sqrt{2/d}$, so the density ratio has the same bounds. The kernel $K_0$ is uniformly positive and bounded there by convergence and positivity. The calculation with $\eta=zw_d'/w_d$ above gives $z(1/w_d-w_d)\le d$, while the power series gives $M_1(z)\le(z/d)M_0(z)$. Consequently

$$
          \frac{2z}{\sqrt{d^2+4z^2}+d}\le w_d(z)\le z/d ,
$$

which controls the last ratio even at small $\rho$. At $s=0$ take the limit, or use the nonzero projection on the standardized variable. For $d=\infty$ differentiate the ordinary conditional normal probability. The formula becomes the normal density ratio times the normal probability kernel, with final factor one.
