# A height restriction on the possible quadratic orbit

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article A140](paper.md)  /  Supplement

Suppose equality in the article holds with one irreducible quadratic and three rational linear factors. Divide all five roots by the sum of the two conjugate roots. The sum is nonzero because there are no opposite roots. For every one of the three normalized rational roots $x=a/b$, in lowest terms with $b>0$, we obtain

$$
\max(|a|,b)>2048.
$$

This is a finite exclusion. It does not exclude such an equality case at unrestricted height.

## Reduction

Write the normalized factors as

$$
(X^2-X+P)(X^3+X^2+mX-k).
$$

The notation is local, with $k$ the product of the three rational roots. It is nonzero. In the notation of the article, the elementary symmetric coefficients are
$b_2=P+m-1$, $c=m-P+k$, and $d=Pm+k$, where $b_2$ denotes the coefficient called $b$ in the article. These formulas follow by multiplication. The two necessary tests are

$$
m=P-k,\qquad (P+m-1)(1-P)+2(Pm+k)=0.
$$

Substitution simplifies the second equation to $(3-k)P+k-1=0$. Thus $k$ cannot equal three and $P=(k-1)/(k-3)$. Evaluating the cubic at a nonzero rational root $x$ and clearing $k-3$ gives

$$
(x+1)k^2-(x^3+x^2+4x+3)k+x(3x^2+3x+1)=0.
$$

For $x=-1$ the linear equation gives $k=1$, so $P=0$, already impossible. Otherwise the discriminant must be a rational square. With $x=a/b$ as above the integer

$$
(a^3+a^2b+4ab^2+3b^3)^2
-4(a+b)a(3a^2+3ab+b^2)b^2
$$

is that discriminant multiplied by $b^6$. If an integer is a rational square, it is an integer square. We can therefore check it using only integer arithmetic.

## Exhaustion and final test

The [program](quadratic-orbit.py) enumerates all numerators from $-2048$ through $2048$ and all denominators from one through $2048$, restricting to coprime pairs and nonzero numerators. Its preliminary sieve keeps every residue whose displayed integer is a square modulo 120. For each fixed denominator the loops start at the least numerator in the search interval with each permitted residue and proceed in steps of 120. The exact integer square root then leaves only $-2,-1,1/2,1$.

For each of these rational roots, solve the equation in $k$ exactly and recover $P,m$. A real irreducible quadratic requires $1-4P$ to be positive and nonsquare. The other two rational roots have sum $-1-x$ and product $k/x$, so $(1+x)^2-4k/x$ must be a positive rational square. No candidate passes both tests. The [exact output](quadratic-orbit.txt) lists the two discriminants for each surviving root and product.

Run the check from this directory with Python 3.9 or newer.

    python -B quadratic-orbit.py
