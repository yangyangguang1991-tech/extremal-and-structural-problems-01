# Gaussian integers and an eight-term ideal power-sum constant

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A009

The first two possible 2-adic valuations for the constant of an ideal eight-term power-sum identity are six and seven. We characterize both by residue counts. In particular, an integral common mean forces valuation at least eight without any symmetry assumption. A search by Gaussian norms recovers Chen Shuwen's prime example and a second witness. The resulting greatest common divisor depends on whether the common mean is required to be integral.

## The constant and the existing results

Let $X,Y$ be multisets of eight integers and write $F_X(T)=\prod_{x\in X}(T-x)$. By Newton's identities equality of the power sums in degrees one through seven for distinct multisets is equivalent to

$$
                  F_X(T)-F_Y(T)=C\ne0
$$

with $C$ constant. We use the same convention over the 2-adic integers. Swapping lists changes the sign. Common translation leaves the constant unchanged, and common multiplication by $r$ multiplies it by $r^8$.

[Filaseta and Markovich, pages 3 and 4](https://people.math.sc.edu/filaseta/papers/PTEProblemPaper2016Submitted.pdf#page=3) give the known odd part of the integer gcd, recall Tarry's example and prove the lower bound six for the 2-adic valuation. See also [Coppersmith, Mossinghoff, Scheinerman and VanderKam, Table 1](https://arxiv.org/pdf/2304.11254#page=7). The [companion note PC-ESP-01-A002](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A002/paper.md) uses the same two witnesses for the unrestricted gcd and provides a separate multiplicity proof for the odd primes. Here we focus on the low valuations and the common mean.

## The two smallest valuations over the 2-adic integers

The following argument does not assume symmetry. For an ideal solution in $\mathbb Z_2$ of size eight with nonzero constant, let $e=v_2(C)$. We recover $e\ge6$ and characterize the two lowest levels.

**Valuation six.** Each class modulo four contains two entries on each side. Within each class the two entries of $X$ lie in one child modulo eight and the two entries of $Y$ in the other.

**Valuation seven.** Each class modulo eight occurs once on each side. In each such class the two opposite-side entries differ modulo sixteen.

In either description the condition is necessary and sufficient among ideal solutions. Both imply

$$
             \sum X=\sum Y\equiv4\pmod8.
$$

Consequently if the common arithmetic mean is in $\mathbb Z_2$, then $e\ge8$. This holds without assuming each multiset is invariant under reflection about that mean.

To prove the assertions choose nonnegative representatives $x',y'$ modulo $2^{12}$. Let

$$
                D(z)=\sum_{x\in X} z^{x'}-\sum_{y\in Y} z^{y'} .
$$

For $0\le j\le7$ the coefficient of $(z-1)^j$ is divisible by $2^8$. Multiplication by $j!$ makes it the difference of falling factorial sums, zero modulo $2^{12}$ by equality of the original power sums, and $v_2(j!)\le4$. Thus $D(-1)$ is a multiple of $256$ with magnitude at most sixteen. It vanishes, so the parity counts agree.

For any $x\in X$ we have $e=\sum_{y\in Y} v_2(x-y)$ by evaluating the product identity, and the same holds with the roles reversed. Suppose $e\le7$. The larger parity count $m$ satisfies $4\le m\le e$ by the product formula. At $i^2=-1$, we have $(i-1)^8=16$, so $D(i)$ is divisible by sixteen in $\mathbb Z[i]$. With $\Delta_j$ denoting the difference of counts in class $j$ modulo four, parity gives $D(i)=2\Delta_0+2i\Delta_1$. As $|\Delta_j|\le7$, all four counts agree. Taking a point in a largest class of the heavier parity gives

$$
                    e\ge m+\lceil m/2\rceil .
$$

Hence $e\ge6$ and $m=4$. No class modulo four can contain more than three entries on a side.

There is also a parity restriction one level deeper. In $\mathbb Z[z]/(z^4+1)$ the polynomial $(z-1)^4$ has even coefficients after reduction, so $(z-1)^8$ is a multiple of four. Hence so is $D$. If $d_j$ denotes the difference of counts in class $j$ modulo eight, reduction gives $2\sum_{j=0}^3 d_j z^j$ because $d_{j+4}=-d_j$. The basis $1,z,z^2,z^3$ shows that all $d_j$ are even.

A class of size three modulo four would use up all seven available factors of two for every point in it. No pair from opposite sides in the class could coincide modulo eight. The two sides would occupy opposite children with difference of counts three, impossible. Since each parity contains four points, both of its classes now have size two.

For $e=6$ this leaves no contribution beyond the second level, giving the first description. For $e=7$ every point has exactly one opposite-side neighbor agreeing modulo eight and none agreeing modulo sixteen. If a child is occupied on one side it must therefore have one point on each side. This proves the second description. The converse in each case follows by summing the valuations in one row of the difference array. At six the common sum modulo eight is $2(0+1+2+3)$, at seven it is $0+1+\cdots+7$. Both equal four modulo eight.

## A Gaussian integer construction

Take four Gaussian integers $u_j+i v_j$ of common norm $M$ with $u_j$ odd and $v_j\equiv2\pmod4$. Require

$$
 a_j=u_jv_j/2,\qquad a_1^2+a_2^2=a_3^2+a_4^2,\qquad
 \{a_1^2,a_2^2\}\ne\{a_3^2,a_4^2\}.
$$

For odd $h$ use the four integers in each multiset

$$
 L_j=\left\{(h+\epsilon(u_j+\eta v_j))/2:\epsilon,\eta\in\{-1,1\}\right\}.
$$

Let $X=L_1\sqcup L_2$ and $Y=L_3\sqcup L_4$. With $W=(2T-h)^2-M$, pairing signs gives

$$
 F_{L_j}(T)=\frac{W^2-16a_j^2}{16},\qquad
 C=a_1^2a_2^2-a_3^2a_4^2=-(a_1^2-a_3^2)(a_1^2-a_4^2).
$$

The unequal pairs and equal sums ensure $C\ne0$. Each $a_j$ is odd, with square one or nine modulo sixteen. The valuation is six precisely when one pair consists of two ones and the other of two nines modulo sixteen. Both differences must have valuation three, and the sum relation then forces the fourth residue.

## Two collisions and the gcd

The rows in each group give $(u_j,v_j,a_j)$ in order.

$$
\begin{array}{c|rrr|r}
 M&u_j&v_j&a_j&a_j^2\bmod16\\ \hline
 600445&683&366&124989&9\\
 &747&206&76941&9\\
 &613&474&145281&1\\
 &773&54&20871&1\\ \hline
 67405&237&106&12561&1\\
 &189&178&16821&9\\
 &227&126&14301&9\\
 &141&218&15369&1
\end{array}
$$

The first square sum is $21542167602$. The sorted absolute values of $u_j\pm v_j$ are $(317,541,953,1049)$ and $(139,719,827,1087)$. These are precisely [Chen Shuwen's 2017 prime lists](https://eslpower.org/eslp.htm) for powers two, four and six. Their affine transformation with $h=1087$ gives

$$
\begin{aligned}
 X&=(19,67,273,385,702,814,1020,1068),\\
 Y&=(0,130,184,474,613,903,957,1087).
\end{aligned}
$$

Here $C=83288438828277883200$, of valuation six. The second square sum is $440724762$. Taking $h=367$ gives

$$
\begin{aligned}
 X'&=(0,12,118,178,189,249,355,367),\\
 Y'&=(4,7,133,145,222,234,360,363).
\end{aligned}
$$

Now $C'=-3665689134307200$, with difference factors of valuations three and four. These integer examples also attain both levels over $\mathbb Z_2$.

Tarry's two lists consist of both signs of $(5,14,23,24)$ and $(2,16,21,25)$, respectively. The constant is $1210809600$ and the mean is zero. Put $B=3^3 5^2 7^2\cdot11\cdot13$. Using the quoted odd divisibility, the unrestricted gcd and the gcd for the class with integral mean are respectively

$$
\begin{aligned}
 2^6 B&=\gcd(1210809600,83288438828277883200)=302702400,\\
 2^8 B&=1210809600 .
\end{aligned}
$$

For the second equality the lower bound follows from the residue classification and the upper bound from Tarry alone. Both gcds are unchanged by requiring all sixteen entries to be distinct and positive, since the relevant witnesses have distinct entries and allow a common translation.

## Scope of the comparison

[Caley's thesis, printed page 72](https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/15979d95-3eb1-42e3-8101-ef89e4e9bbbe/content#page=81) reports divisibility by $2^7$ after submission and anticipates $2^8$. For the unrestricted integer gcd the first displayed witness rules out both divisibilities. [Niedbala Giraudin, page 2](https://hexagonmath.org/pdf/2611.00057v1#page=2) uses symmetry about zero for even size. His symmetric valuation eight is consistent with the integral-mean result. [Tsai, Lee and Takahashi, Section 2.2](https://arxiv.org/pdf/2606.07735#page=5) distinguish integral and half-integral symmetry centers. The two Gaussian examples have center $h/2$. To center them at zero while retaining integrality, the map $t\mapsto2t-h$ raises the valuation by eight.

## Reproduction

In the code directory run

```
node gaussian-collisions.cjs
python -B valuation-eight.py
```

The first program enumerates positive $u,v$ in the required congruence classes with $u^2+v^2\le600445$. It groups by norm and then by sums of two squares of the $a_j$, allowing repeated choices. For each collision it uses the largest $u_j+v_j$ as $h$ and keeps nonzero constants with gcd one among all entries. Small coordinates and products are exact safe integers. Power sums, collision keys and constants use arbitrary-precision integers. Exactly the two displayed collisions survive in increasing order of norm. This is a cutoff in one construction and gives no height minimum over all solutions.

The second program checks the small residue profiles independently, reconstructs the lists and multiplies all linear factors over the integers. It also checks the seven power sums, the signed constants, the common sums modulo eight and the gcd of the witnesses. The general lower bounds require the proofs and prior divisibility results above.
