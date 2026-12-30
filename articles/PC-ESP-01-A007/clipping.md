# A Lipschitz estimate for the clipped exponential

[Article](paper.md)

Let $0\le c\le .42$, $0\le\epsilon\le.026$ and $0<z\le1$. Write $u=-\log z$, $m=\min(u,10)$ and
$$
 g_c(z)=z e^{\epsilon m}|m-c|,\qquad
 D(z)=z^{1-\epsilon}(u-10)_+ .
$$
Set both values at zero to zero. The exponential has to use the clipped argument. A weight with the uncut power $z^{1-\epsilon}|m-c|$ would have unbounded ratio to $z$ at zero for every $\epsilon>0$.

The lower branch of $g_c$ is linear of slope $(10-c)e^{10\epsilon}$. On the upper branch the absolute derivative away from the corner is $e^{\epsilon u}|(1-\epsilon)(u-c)-1|$. Its bound is $10e^{10\epsilon}$ because $0\le u\le10$. Continuity at the cutoff and the corner gives this Lipschitz constant on the whole unit interval. The pointwise bound $g_c(z)\le z^{1-\epsilon}|u-c|$ follows separately on each branch.

Split the exponential difference at $m$. The mean value theorem gives
$$
 z|e^{\epsilon u}-e^{c\epsilon}|
 \le \epsilon D(z)+\epsilon e^{c\epsilon}g_c(z) .
$$
For the second summand use $\max(m,c)\le m+c$. This bounds the difference of kernels before taking norms. It does not require a bound on the derivative of the uncut power at zero. The excess term is estimated by the layer integral in the article, and only $g_c$ is compared at the extremizer and at the sinc function.

For the uncentered estimate use $c=0$ and $\epsilon\le.01$. The centered estimate uses $c=.42$. The printed assumptions on the admissible range, real-axis moments and tail are needed in each case. In particular the first two estimates give
$$
 \sqrt{.88}+.02<.96,\qquad
 \sqrt{.874-.84\cdot .422+.42^2\cdot1.014}+.02<.856.
$$
The two centered extensions use the same split with their stated moment estimates. All four applications retain their original numerical caps. The later signed projection estimates use a different centered residual whose lower branch is also linear.
