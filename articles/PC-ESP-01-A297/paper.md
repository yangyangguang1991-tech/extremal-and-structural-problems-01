# A check of the leading term using negative binomial and Poisson mixtures

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A297

We enclose 30 half-volume ball probabilities by an integer calculation using Poisson and negative binomial recurrences. The experiment checks the leading high-rank deficit predicted in [companion note PC-ESP-01-A296](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A296/paper.md). All comparisons in this note are finite.

## The joint gamma law

Let $X,Y$ be standard Gaussian vectors in $k$ dimensions with corresponding correlation $\rho$ and independent coordinate pairs. Write $p=k/2$, $s=\rho^2$, $U=|X|^2/2$, $V=|Y|^2/2$. A two-dimensional Gaussian integral for each coordinate gives

$$
 \mathbb E e^{-tU-uV}=[1+t+u+(1-s)tu]^{-p}.
$$

This is the classical Kibble bivariate gamma law. For the negative binomial mixture and the earlier work of Wicksell and Kibble see [LMoudden and Marchand, Example 1.1](https://www.usherbrooke.ca/mathematiques/fileadmin/sites/mathematiques/documents/Recherche/Publications/Rapports_de_recherche/rr171.pdf#page=2). For any real $p>0$, take $J$ with probability generating function $((1-s)/(1-sz))^p$. Given $J=j$, take independent gamma variables of shape $p+j$ and scale $1-s$. Substitution into the generating function gives the displayed transform. Thus the representation holds by uniqueness, and each marginal is a unit-rate gamma of shape $p$. We use $G_p$ for such a variable, and $x_p$ for its median.

## Quantities compared

For $0<s<1$ the probability that both Gaussian vectors belong to the half-volume exterior equals the corresponding probability for the interior, by complementation. Write

$$
 \begin{aligned}
 S&=\sum_{j\ge0}\Pr(J=j)\left[\Pr(G_{p+j}>x_p/(1-s))\right]^2,\\
 G&=\tfrac14+\arcsin(s)/(2\pi),\qquad
 C=\frac{s(5-s)\sqrt{1-s}}{18\pi(1+s)^{5/2}},\qquad
 R=k(G-S)/C .
 \end{aligned}
$$

The expression for $S$ follows from the mixture. The constant $G$ is the large-rank limit since the standardized squared norms converge jointly to a standard normal pair of correlation $s$, the standardized medians tend to zero and the quadrant formula follows from a planar angle. We take $C$ as the coefficient to test. A leading term $C/k$ would give $R\to1$.

## Integer enclosures

For integer $m$ the gamma upper tail at $x$ equals $\Pr({\rm Poisson}(x)<m)$ by integration by parts. Run **node 157L-verify.cjs** in the code directory. It computes both probability sequences by setting a mode weight equal to one, recursing down to zero and up to a certified truncation point, then dividing by the total weight. The forward ratios at index $j$ are $x/(j+1)$ and $(p+j)s/(j+1)$, respectively. Both are nonincreasing here since $p\ge1$. Suitable modes are $\lfloor x\rfloor$ and $\lfloor(p-1)s/(1-s)\rfloor$. At a right cutoff with ratio $r<1$, the omitted weight is at most the current weight times $r/(1-r)$. Use one as an upper bound for any omitted conditional probability squared.

The median is bracketed at checked endpoints and then bisected. Both endpoints give bounds for every conditional tail by monotonicity. All weights are integer multiples of $10^{-36}$ with outward rounding. A square root uses enclosing integer roots. For $s=1/2$ use $G=1/3$. Otherwise $s=2c/(1+c^2)$ for $c=40,10,3,2$ and $\arcsin s=2\arctan(1/c)$. Alternating series with next-term error and Machin's formula for $\pi$ enclose the constants.

## Results

In both tables $l\le10^{13}S\le l+1$ and $m\le10^9 R\le m+1$. Columns use the squared correlation.

$$
 \begin{array}{r|r|rr}
 k&s&l&m\\ \hline
 8&80/1601&2574803125324&1008513168\\
 8&20/101&2804327132802&1078932522\\
 8&1/2&3319003387708&1122839118\\
 8&3/5&3511351374972&1124114454\\
 8&4/5&3967259600932&1122414506\\
 32&80/1601&2578377142205&1003691632\\
 32&20/101&2814197651079&1020683990\\
 32&1/2&3330049729324&1029162043\\
 32&3/5&3521230724822&1029354727\\
 32&4/5&3973870506639&1028987083\\
 128&80/1601&2579265745637&1001026740\\
 128&20/101&2816502385301&1005205361\\
 128&1/2&3332529957930&1007190232\\
 128&3/5&3523446307592&1007232922\\
 128&4/5&3975355190498&1007144478
 \end{array}
$$

## Higher ranks

The same outward rounding conventions apply.

$$
 \begin{array}{r|r|rr}
 k&s&l&m\\ \hline
 512&80/1601&2579487167029&1000263230\\
 512&20/101&2817067707647&1001303095\\
 512&1/2&3333133566091&1001791260\\
 512&3/5&3523985411785&1001801618\\
 512&4/5&3975716570520&1001779720\\
 2048&80/1601&2579542469728&1000066217\\
 2048&20/101&2817208353380&1000325877\\
 2048&1/2&3333283458516&1000447421\\
 2048&3/5&3524119280746&1000449991\\
 2048&4/5&3975806314861&1000444530\\
 8192&80/1601&2579556292000&1000016579\\
 8192&20/101&2817243471934&1000081475\\
 8192&1/2&3333320868811&1000111830\\
 8192&3/5&3524152691565&1000112472\\
 8192&4/5&3975828713581&1000111107
 \end{array}
$$

All 30 gaps are positive. At rank 8192 the five ratios are between one and $1.00012$. The calculation uses no Fourier inversion or asymptotic approximation to evaluate $S$. It establishes neither convergence of the ratio on an infinite sequence nor a comparison with arbitrary measurable sets.
