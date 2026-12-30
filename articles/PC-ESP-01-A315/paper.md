# Interval checks of joint tail probabilities at complementary volumes

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A315

We enclose the joint Gaussian exterior-tail probability at complementary volumes in thirty examples. A negative binomial mixture and a power series for the normal limit give a direct check of the leading term in [companion note PC-ESP-01-A314](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A314/paper.md), independent of the dimension expansion.

## Quantities

For $z=1/2,1$ let $a=\Phi(-z)$, $b=1-a$, with $\Phi$ the standard normal distribution function, and encode $z$ by $q=1/z^2$. Let $J$ be the joint probability that both Gaussian lengths are in their respective upper tails of masses $a,b$ in dimension $d$, at squared coordinate correlation $s$. Let $G$ be the probability for two standard normal variables of correlation $s$ to exceed $z,-z$ respectively. With $g_s$ their joint density, the ratio tested is

$$
 R=\frac{d(G-J)}{s(1-s)[5-s+(1+s)z^2]g_s(z,-z)/(9(1+s)^2)}.
$$

The predicted limit is one for fixed $z,s$.

## The joint gamma law

Let $X,Y$ be standard Gaussian vectors in $d$ dimensions with corresponding correlation $\rho$ and independent coordinate pairs. Write $p=d/2$, $s=\rho^2$, $U=|X|^2/2$, $V=|Y|^2/2$. A two-dimensional Gaussian integral for each coordinate gives

$$
 \mathbb E e^{-tU-uV}=[1+t+u+(1-s)tu]^{-p}.
$$

This is the classical Kibble bivariate gamma law. For the negative binomial mixture and the earlier work of Wicksell and Kibble see [LMoudden and Marchand, Example 1.1](https://www.usherbrooke.ca/mathematiques/fileadmin/sites/mathematiques/documents/Recherche/Publications/Rapports_de_recherche/rr171.pdf#page=2). For any real $p>0$, take $N$ with probability generating function $((1-s)/(1-sz))^p$. Given $N=j$, take independent gamma variables of shape $p+j$ and scale $1-s$. Substitution into the generating function gives the displayed transform. Thus the representation holds by uniqueness, and each marginal is a unit-rate gamma of shape $p$. We use $G_p$ for such a variable, and $x_p$ for its median.

## Interval calculation

Run **node 158B-mixture.cjs** in the code directory. All endpoints are integer multiples of $10^{-36}$ rounded outward. For integer shape $k$ the upper gamma probability at $x$ is $\Pr(\mathrm{Poisson}(x)<k)$ by repeated integration by parts. The program brackets the two quantiles separately by bisection. Given the mixing index, it multiplies the two upper probabilities at those thresholds divided by $1-s$ with common shape $p+j$. Monotonicity gives the enclosure from the quantile endpoints. For the Poisson and negative binomial weights normalize at a mode, recur in both directions with forward ratios $x/(j+1)$ and $s(p+j)/(j+1)$ respectively, and bound a remaining right tail by the last weight times $r/(1-r)$ if the next ratio is $r<1$. The ratios are nonincreasing for these parameters. A missing conditional probability product is bounded by one.

To enclose $a$, use half the upper gamma probability with shape $1/2$ at $1/(2q)$. Its lower probability is $e^{-x}x^p/\Gamma(p+1)$ times the sum of $x^j/(p+1)_j$ over $j\ge0$. Once subsequent ratios are below half the last term bounds the omitted tail. Use the same tail bound for the positive exponential series before inversion, checking the argument is at most four after reduction. Integer square roots enclose radicals and Machin's formula with alternating series encloses $\pi$.

## The normal limit

Differentiation of the normal density in correlation equals its mixed spatial derivative. Integrating over the tails gives

$$
 G=a(1-a)+\frac{e^{-1/q}}{2\pi}\int_0^s H(v)\,dv,\qquad
       H(v)=e^{-v/(q(1-v))}/\sqrt{1-v^2}.
$$

Put $d_m=q^m m![v^m]H(v)$, zero at negative indices. From $(1-v)^2(1+v)H'=[v(1-v)-(1+v)/q]H$ obtain

$$
 d_0=1,\qquad
 d_{m+1}=(qm-1)(d_m+qm d_{m-1})-q^3m(m-1)^2d_{m-2}.
$$

Integrate through $m=511$. On $|v|=9/10$, $\operatorname{Re}(1/(1-v))>0$ gives $|H|\le e/\sqrt{1-0.9^2}<7$. Cauchy's bound gives an integrated tail below $63(8/9)^{512}$ for $s\le4/5$.

## Results for the smaller normal threshold

Here $q=4$, hence $z=1/2$. In both tables $l\le10^{13}J\le l+1$ and $m\le10^9 R\le m+1$.

$$
 \begin{array}{r|r|rr}
 d&s&l&m\\ \hline
 8&1/5&2365814508026&1078373344\\
 8&1/2&2712954102318&1125650165\\
 8&4/5&3018935373981&1132721826\\
 32&1/5&2373514259348&1020627584\\
 32&1/2&2720234662910&1029775345\\
 32&4/5&3021056035023&1031153266\\
 128&1/5&2375313190936&1005195217\\
 128&1/2&2721865567010&1007338229\\
 128&4/5&3021528213325&1007663311\\
 512&1/5&2375754471556&1001300787\\
 512&1/2&2722262255532&1001827932\\
 512&4/5&3021642917433&1001908053\\
 2048&1/5&2375864258202&1000325314\\
 2048&1/2&2722360750585&1000456568\\
 2048&4/5&3021671389052&1000476527
 \end{array}
$$

## Results for the larger normal threshold

Here $q=1$, hence $z=1$.

$$
 \begin{array}{r|r|rr}
 d&s&l&m\\ \hline
 8&1/5&1435439104154&1076046136\\
 8&1/2&1546105616734&1139385807\\
 8&4/5&1585903185042&1181623787\\
 32&1/5&1438976706524&1020387179\\
 32&1/2&1548134919249&1032779552\\
 32&4/5&1585970947896&1041291611\\
 128&1/5&1439805249370&1005152299\\
 128&1/2&1548584426161&1008063618\\
 128&4/5&1585985451666&1010084092\\
 512&1/5&1440008541965&1001291062\\
 512&1/2&1548693463389&1002007700\\
 512&4/5&1585988942858&1002506375\\
 2048&1/5&1440059121430&1000322944\\
 2048&1/2&1548720518337&1000501412\\
 2048&4/5&1585989807488&1000625682
 \end{array}
$$

All thirty cases have $J<G$. At $d=2048$ the six ratios lie between $1.00032$ and $1.00063$. They test specific parameter choices. Uniform convergence, adjacent switches and optimality over measurable sets require analytic proofs.
