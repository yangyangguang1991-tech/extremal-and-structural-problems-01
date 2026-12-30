# Dimension dependence of orientation differences and bivariate quantile asymptotics

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A310

The difference between the two equally oriented radial pair probabilities is of order $\rho^2|1-a-b|/\sqrt d$ on compact volume ranges, uniformly for correlations bounded away from unit modulus. We compute the first term with an error retaining both vanishing factors. Thus even at two fixed noncomplementary volumes, the less favorable pair approaches the better one in score as dimension grows.

We give the underlying heat comparison of [companion note PC-ESP-01-A306](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A306/paper.md) and develop a smooth high-dimensional expansion for use in [companion note PC-ESP-01-A311](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A311/paper.md) and [companion note PC-ESP-01-A314](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A314/paper.md).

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
