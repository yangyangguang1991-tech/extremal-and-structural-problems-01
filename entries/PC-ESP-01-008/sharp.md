# The order of the minimum separating weight for projective flats over growing fields

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [Question 008](README.md) · [PDF](sharp.pdf) · [TeX](sharp.tex) · [Computations](evidence.md) · [Source](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/entries/PC-ESP-01-008/sharp.md)

## Abstract

Let $k=d+r$ with $d,r$ fixed and positive. We consider the minimum total multiplicity of a spanning multiset of projective points whose intersections with the vector $d$-spaces all have different sizes. We give a proposed upper bound of order $q^{(d+1)r}$ for every prime power $q$. The lower bound of this order follows by counting incidences. The construction uses a fixed number of blocks per field element. It stores auxiliary labels for the columns before the last pivot at two positions in each group of powers of $q$. A shift on points with first coordinate nonzero allows one of these positions to be read without interference. The choice of position depends on the first pivot.

## 1. Problem and statement

Write $\mathcal P$ for the one-dimensional subspaces of $\mathbb F_q^k$. For an integer weight $w\ge0$ on $\mathcal P$, put $w(U)=\sum_{v\subset U,\ v\in\mathcal P} w(v)$. We require distinct sums on all vector $d$-subspaces $U$, and spanning support. Denote the least total weight by $\nu_r(k,q)$, following [Li, Li and Luo, Problem 5.3](https://arxiv.org/pdf/2610.42006#page=24). We address the order of growth with $k,r$ fixed.

**Claim.** There are constants $0<c_k<C_k<\infty$ such that
$$
 c_k q^{(d+1)r}\le \nu_r(k,q)\le C_k q^{(d+1)r}.
$$

The number $M$ of spaces is $\asymp_k q^{dr}$ and the number $L$ through a fixed point is $\asymp_k q^{(d-1)r}$ by the product formula for Gaussian binomial coefficients. Therefore $L\sum_v w(v)\ge M(M-1)/2$. This gives the lower bound.

We prove the upper estimate for $d\ge3$. For $d=1$ number the points consecutively from one. For $d=2$ the proof below works with a single copy of each auxiliary label, as specified in Section 5. We assume $q$ sufficiently large in terms of $k$. For the remaining finitely many fields, different powers of two on the individual points suffice. The constants in the proof can be very large. We make no claim about the leading constant or about simultaneous growth of $k$ and $q$.

The argument develops the use of translated symbols in the [affine tests](affine-tests.md) and the use of a reserved residue in the [coordinate chart construction](chart.md). All ingredients of the present bound are given below. The crucial change is to distinguish the columns before and after the last pivot. Only the first part can lose positions in the recovery argument. The second part can be read in column order even at positions where some tests have deficient rank.

## 2. A fixed number of symbols

Put $J=kd+1$ and $E=2J$. The integer $N$ will be sufficiently large in terms of $k$, independently of $q$. The following construction uses $n_*$ positions with $N\le n_*\le 2N$. Write $q=p^e$. Fix a basis of $\mathbb F_q$ over $\mathbb F_p$.

At any one position we will encounter at most $K=2^k$ translates, indexed by distinct subsets $S$ of the $k$ coordinates. Fix a bijection $b$ from these subsets to $0,\ldots,K-1$. Use positive integers
$$
 \lambda_S=1\quad(p>K),\qquad
 \lambda_S=p^{b(S)}\quad(p\le K).
$$
These are bounded in terms of $k$. At position $l$ use an integer symbol $f_l(x)$ between zero and $2D_l$, with
$$
 q^{1/(2N)}\le D_l\le 2q^{2/N},\qquad
 \prod_l D_l\le 2^{2N}q .
$$

We need the following property. For $x,y\in\mathbb F_q$ suppose that outside at most $E$ positions there is an equality
$$
 \sum_{S\in\mathcal S_l}\lambda_S
       \big(f_l(x+a_{Sl})-f_l(y+a_{Sl})\big)=0.                 \tag{1}
$$
Here $\mathcal S_l$ can be any nonempty collection of distinct subsets and each $a_{Sl}$ is arbitrary but common to the two arguments. There is a fixed symmetric set $\mathcal D_E$ of at most $O_k(q^{2E/N})$ differences containing $x-y$ for every such choice. With no exceptional positions the corresponding set $\mathcal D_0$ has size $O_k(1)$. The constants may depend on the fixed choice of $N$.

**Many basis coordinates.** If $e\ge N$, split the basis coordinates into $N$ blocks with lengths differing by at most one. A block of length $v$ has $D_l=p^v$. Use the base-$p$ integer of the block, with digits in $[0,p-1]$ in a fixed order. The lengths are between $e/(2N)$ and $2e/N$. If the strings of $x,y$ differ first at place $a$, starting from the units place numbered zero, every translated integer difference has valuation $a$ and the same nonzero residue after division by $p^a$ and reduction modulo $p$. For $p>K$ the sum of at most $K$ copies of that residue is nonzero. For $p\le K$ the summands in (1) have distinct valuations. Thus (1) forces equality of the strings. Only exceptional blocks can differ. Their identities and their possible differences give the asserted bounds.

**Few basis coordinates.** If $e<N$, put $m=\lceil N/e\rceil$ and $D=\lceil p^{1/m}\rceil$. There are $em$ positions. Use $D_l=D$ throughout. The size bounds follow from $N\le em<2N$ and $D\le2p^{1/m}$. For sufficiently large $q$ we have $p>K$. For a basis coordinate $a\in\mathbb F_p$ and $0\le j<m$ use the symbol
$$
 D+\operatorname{round}\big(D\langle D^j a/p\rangle\big).
$$
Here $\langle z\rangle$ denotes reduction to $[-1/2,1/2)$ and an integer representative of $a$ is used. Rounding means nearest integer, with ties away from zero.

Let $B$ be the least common multiple of $1,\ldots,K$. For sufficiently large $q$ it is prime to $p$. Write $b'$ for the difference in the selected basis coordinate and $z_j=\langle BD^j b'/p\rangle$ for $0\le j\le m$. If $c=|\mathcal S_l|$, summing the rounding errors in (1) gives
$$
 \|cD^j b'/p\|_{\mathbb R/\mathbb Z}\le c/D .
$$
Indeed the sum of the differences of centered representatives before multiplication by $D$ is congruent to $cD^j b'/p$ modulo one. Each pair of roundings costs at most one in the sum of integer symbols. Multiplication by $B/c$ gives $|z_j|\le B/D$. Consequently $Dz_j-z_{j+1}$ is an integer with $O_k(1)$ choices at every ordinary position and $O(D)$ choices at every exceptional one. Knowing all $m$ integers puts $D^m z_0$ in a half-open interval of length one. The grid for $z_0$ has step $1/p$ and $D^m\ge p$. This determines at most one $z_0$, hence at most one $b'$. Multiplying the counts over the coordinates and summing over the bounded number of ways to choose the exceptions proves both bounds. Taking the union with the negatives preserves them.

For $a=0,E$, join distinct field elements whose difference lies in $\mathcal D_a$. Greedy coloring of this graph uses at most $1+|\mathcal D_a|$ colors. Use nonnegative integers starting from zero for these colors, denoted by $c_0$ and $c_E$. In particular a difference in $\mathcal D_a$ between two elements of equal color forces equality.

## 3. Slices and data of bounded size

A space has a unique reduced row echelon generator with pivots $i_1<\cdots<i_d$ and nonpivots $h_1<\cdots<h_r$. Write $x_{th}$ for its entries. On projective points we normally set the first nonzero coordinate $v_i$ equal to one. Within the space, $i$ must be a pivot $i_t$. This slice consists of row $t$ plus arbitrary combinations of the lower rows.

For $i<h$ and $S\subseteq\{i+1,\ldots,h-1\}$ of size $s\le d-1$ put
$$
 g=\max\{h-d,h-i-s\}.
$$
Keep the triple only for $1\le g\le r$. For every position $l$ impose the test
$$
                 v_j=a_{ihSlj}\quad(j\in S)
$$
in this normalization. The empty test always succeeds. The left sides are coordinate projections. Only the right sides will vary with the position.

For a fixed space and leading pivot $i_t=i$, let $\rho$ be the rank of the columns $S$ restricted to the rows below $t$. A nonempty test slice has $q^{d-t-\rho}$ points. A position is called good for the space if every test with $\rho<s$ on a leading pivot has empty slice. At a good position the nonempty tests are exactly those with independent restrictions. Such tests are nonempty at every position.

Choose the right sides independently and uniformly. For $\rho<s$ the hit probability is $q^{\rho-s}\le1/q$. The number of tests at one position is bounded in terms of $k$. Independence across positions and a union bound over at most $q^{kd}$ spaces give probability at most
$$
 q^{kd}\binom{2N}{J}(C_k/q)^J=o(1)
$$
that some space has at least $J$ bad positions. Fix a successful choice. For any pair of spaces fewer than $E$ positions are bad for either one.

We describe the bounded data that can be made equal whenever two final sums are equal. We use the following types of functions on points.

* For each system of homogeneous linear equations needed below take the indicator that they all hold, including all successive initial subsystems. Include every coordinate zero set. For a normalized slice, use the homogeneous equations obtained by multiplying each right side by the normalizing coordinate. Include the additional zero constraints on that coordinate and on the tested coordinate, separately and together.
* For the coordinate slices obtained by setting some coordinates to zero and normalizing another to one, include $c_0$ of the ratio at a tested coordinate on the slice, extended by zero elsewhere. We use every choice of zero set, normalizing coordinate and tested coordinate distinct from it.
* For each main test at each position use one further bounded label on the corresponding slice. Its value is a coarse interval index of $f_l(v_h)$ defined in Section 6. Again extend it by zero.

All lists have bounded length because $N$ is fixed. A projective solution count for a homogeneous system on a space of dimension $d$ is $(q^a-1)/(q-1)$ for some $a$. Adding one equation leaves this count unchanged or, if $a>0$, decreases it by $q^{a-1}$. Thus residues of each count at its own prime different from $p$ recover the exact counts inductively, starting from $a=d$. In particular these data determine all column ranks, all pivot positions and all test sizes.

In a normalized nonempty slice the tested coordinate is constant or uniform. To tell which, consider the vector solution space to the homogeneous equations before normalization. The normalizing functional is nonzero there. The tested functional is constant after normalization precisely when it vanishes on the kernel of the normalizing functional in that solution space. The extra zero constraints detect this condition. In the uniform case the sum of any given function of that coordinate is known exactly. In the constant case the normalized slice size is a power of $q$, invertible at the assigned prime. A prime larger than the label range therefore recovers the label and the exact sum of that label. Taking the pivot columns as a basis and setting all but one of them to zero recovers $c_0(x_{th})$ for every reduced entry.

For precision, assign a different prime to each bounded function, larger than its values and different from $p$. These primes can be bounded in terms of $k$ by taking a fixed sufficiently long list and omitting $p$. Let $A$ be their product. If $u$ is one of the functions, let $e_u\in[0,A)$ be one at its prime and zero at every other prime, by the Chinese remainder theorem. For the nonnegative integer weight $W$ of Sections 4 and 5 use
$$
 w(v)=1+AW(v)+\sum_u e_u u(v).
$$
The known number of points on each space allows removal of the constant. The preceding argument shows that equality of final sums gives equality of all the bounded data and of the integer sums of $W$. These extra labels cost $O_k(q^{k-1})$ in total and the constant gives spanning support.

## 4. Main terms and their powers

Choose a positive integer $H$ greater than ten times one plus the sum of the upper bounds on all $\lambda_S$ over the retained triples. Increase it if necessary to exceed ten times the number of auxiliary slots defined in Section 5. Set
$$
 \beta_l=H D_l,\qquad R_l=\prod_{v<l}\beta_v,\qquad P=\prod_l\beta_l=O_k(q).
$$
The integer $H$ can be chosen before $N$. The order of positions is fixed, starting at one.

For a point with leading coordinate $i$, for each retained triple and each $l$ for which the test succeeds, add to $W(v)$ the term
$$
       q^{s+d(g-1)-\sigma} R_l\lambda_S f_l(v_h),
 \qquad
 \sigma=\begin{cases}
 d-1 & i=1,\ g\ge2,\ s<d-1,\\
 0 & \text{otherwise}.
 \end{cases}                                                   \tag{2}
$$
There are no negative point exponents. For each test and position the ambient support has size $q^{k-i-s}$. As $\sum_l R_l D_l=O_k(q)$, the cost is at most
$$
 O_k(q^{k-i+d(g-1)+1})\le O_k(q^{(d+1)r})
$$
per triple. A point with leading coordinate one is possible only when $i_1=1$, in which case $t=1$.

Compare two spaces with equal bounded data. Empty tests contribute nothing and uniform sums agree exactly, so remove them. On constant nonempty slices the contribution to the space sum has degree
$$
             z=d(g-1)+d-t+s-\rho-\sigma                       \tag{3}
$$
in powers of $q$, with coefficient $R_l\lambda_S f_l(v_h)$. In particular this degree is nonnegative. At good positions only $s=\rho$ occurs. Call the degrees $d(g-1),\ldots,dg-1$ group $g$. At a good position a shifted term occupies the first degree of its group. An unshifted one occupies degree $dg-t$. A tested pivot $h$ is always uniform on a nonempty slice because the pivot row at $h$ vanishes at all earlier coordinates.

## 5. Two copies of the auxiliary information

For each $2\le j\le r$ let $B_j=\{1,\ldots,d+j-1\}$. Use all triples $(T,i,h)$ with $T\subset B_j$ of size $d-1$, $i\in T$ and $h\in B_j\setminus T$. The slice has $v_i\ne0$ and $v_{T\setminus\{i\}}=0$. On it use the color $c_E(v_h/v_i)$. In this definition there is no condition on the leading position. For each such triple use the point exponents
$$
                 a_j=d(j-1),\qquad b_j=dj-2 .                  \tag{4}
$$
For $d=2$ these agree and we use only one copy. Give every choice of $j$, triple and copy its own slot $w_0=0,\ldots,M_0-1$. These slot numbers are distinct across groups too. Take $M=\max(1,M_0)$.

We now specify how large $N$ must be. Put $F=32M(E+1)$ and take $N>F+E+2$. With
$$
      B'=\lfloor q^{1/(8NM)}\rfloor,\qquad
      B''=\lfloor q^{1/(4NM)}\rfloor,
$$
every color $c_E$ has a base-$B'$ representation with at most $F$ digits for large $q$. Indeed $F/(8NM)=4(E+1)/N>2E/N$. Treat the digits, starting from the units place, as coefficients of an integer polynomial $P_c$ of degree less than $F$. Its values at $l=1,\ldots,n_*$ lie in $[0,B'')$ for large $q$, since they are $O_k(B')$. Equality of the values at $F$ different positions implies equality of the colors by the polynomial root bound over the rationals.

For point exponent $a$ and slot $w_0$, add on the indicated slice
$$
         q^a\sum_{l=1}^{n_*} R_l (B'')^{w_0} P_{c_E(v_h/v_i)}(l)   \tag{5}
$$
to $W$. The whole integer with all its slots at a position is less than $(B'')^M\le q^{1/(4N)}$. This is $o(D_l)$ uniformly in $l$. The ambient support of each slice has $q^{k-d+1}=q^{r+1}$ points. Since $a\le dr-2$ and $\sum_l R_l q^{1/(4N)}=O_k(q)$, the total cost is $O_k(q^{(d+1)r})$.

For a nonempty constant slice on a space let $b$ be the column rank of $T$. Its size is $q^{d-b}$, so the degree of (5) in the space sum is $a+d-b$. It is at least $a+1$ and equals $a+1$ precisely for independent $T$. Uniform contributions can again be removed exactly. All these distinctions are given by the bounded data. For a fixed degree each slot contains at most one evaluation in either space.

## 6. Recovering the separate equalities

After removal of uniform and empty contributions, write the difference of two sums as
$$
             \sum_z q^z C_z,\qquad C_z=\sum_l R_l A_{zl}.
$$
The coefficient $A_{zl}$ is the signed difference of the main and auxiliary contributions at degree $z$ and position $l$, with the factors $q^z R_l$ omitted. Terms have the same degree in both spaces by the known ranks and slice sizes. In particular $|A_{zl}|<\beta_l$ by the bound on $H$ and the slot size in Section 5.

To guarantee $|C_z|<q$, let $C_*$ be a constant upper bound on $P/q$, for example $(2H)^{2N}$. Choose an integer $D_*>10 C_*$. In the last position only, the coarse interval label of Section 3 is
$$
                  \lfloor D_* f_l(v_h)/D_l\rfloor .
$$
Use zero in all other positions. Equal labels on constant main slices bound each last-symbol difference by $D_l/D_*$. The contribution from the auxiliary slots there is $o(D_l)$. Hence the last position contributes at most $P/D_*+o(P)$ to $|C_z|$. Earlier positions together contribute less than $R_{n_*}=P/\beta_{n_*}=o(q)$ by the mixed radix bound. This proves the required strict inequality.

Equality of sums now forces $C_z=0$ for every degree by successively reducing modulo $q$ and dividing. At fixed $z$ the same argument with radices $\beta_l$ gives $A_{zl}=0$ for every position, since $|A_{zl}|<\beta_l$. These arguments apply also to bad positions. No assertion of independence between symbols is used.

## 7. Reading the auxiliary information

Write $i_d=d+u$ for the last pivot. Exactly $u$ nonpivots precede it. Call those columns the prefix and call subsequent columns terminal. For $u=0,1$ we need no auxiliary information in the prefix. Suppose $u\ge2$. The interval $B_u$ has rank $d-1$. At a position good for both spaces, one of the following degrees has no main contribution remaining after uniform sums are removed.

* If $i_1=1$, use $du-1$. At a good position only an unshifted first row of group $u$ could occur there. Since $u\ge2$ this requires $s=d-1$, hence $g=h-d=u$. The tested column $h=d+u$ is a pivot.
* If $i_1>1$, use $d(u-1)+1$. No shift is possible. This degree requires $t=d-1$. Then $i_{d-1}\ge d$, so again $g=h-d=u$ and the tested column is the last pivot.

For $d=2$ the two degrees agree and the same alternatives hold. It follows from Section 6 that the packed auxiliary integers agree at the selected degree at every common good position. Base-$B''$ expansion gives equality of each slot there, even if other groups or dependent tests also contribute. Each independent $T$ in $B_u$ with constant tested coordinate occurs at that degree by choosing $b_u$ in the first case or $a_u$ in the second. At least $N-E>F$ positions remain. Interpolation gives equality of the corresponding colors.

In particular choose $T$ to be the first $d-1$ pivots. The colors $c_E$ agree for every prefix entry on those rows. We also obtain equality of all constant-slice colors in (5) for $j\le u$, including dependent $T$. To see this, take a basis among the columns constrained to vanish. Adjoin the normalizing column, independent by feasibility. The tested column lies in their span by constancy. Extend the chosen independent set to a basis of $B_u$ omitting the tested column, which is possible because it is already spanned. This choice can be made from ranks alone. The new normalized slice is contained in the old one and has the same tested value. Its color was just recovered. Thus all auxiliary contributions with $j\le u$ agree exactly. For $j>u$ their degrees are at least $du+1$. All auxiliary terms may therefore be discarded in comparing degrees below $du$. When $u=1$ the same conclusion follows directly from (4).

## 8. Recovering entries before the last pivot

For a leading pivot $i=i_t$ and nonpivot $h=h_j>i$, put
$$
 m=h-j,\qquad n=m-t,\qquad e'=i-t.
$$
There are $m$ pivots before $h$, of which $n$ are strictly between $i$ and $h$. The intermediate columns on the lower rows have rank $n$. Indeed they contain those $n$ pivot columns and rows starting after $h$ vanish there. Thus every independent test has $s\le n$. At $s=n$ the group is
$$
        g_0=\max(h-d,j-e').
$$
It satisfies $1\le g_0\le j$, since at least one of the first $j$ nonpivots follows $i$. For fixed $i,t$, this minimum group increases strictly with the nonpivot index $j$. The set of all intervening pivots gives a retained test with $s=n$. It has independent restrictions and makes the tested value constant, including when $n=0$.

For clarity, whenever we compare the same row and tested column with all earlier columns on that row and all needed lower entries equal, a constant test gives values of the form
$$
                   x_{th}+a_{Sl},\qquad y_{th}+a_{Sl}.           \tag{6}
$$
The test equations involve only the preceding columns, and the same choices of lower coefficients solve them for both spaces. The lower rows have the same entries at $h$. Constancy makes the chosen solution immaterial. This also shows that earlier columns have identical contributions when their required data agree.

Suppose $u\ge2$. Read the prefix from row $d-1$ down to row one, and within each row from left to right, skipping the columns before the pivot. Row $d$ is zero throughout this prefix. Use common good positions and the equalities of Section 6, with Section 7 applied. For the target $h=h_j$ take degree $dg_0-t$ unless $i=1$ and $g_0\ge2$, in which case take $d(g_0-1)$. All selected degrees are below $du$.

At an ordinary selected degree the only possible good main terms come from the same row and group. At the first degree of a group, shifted first-row terms could in principle meet unshifted last-row terms. But the last pivot is $d+u$, so every tested column after it has $g\ge h-d>u$. Thus there is no such last-row term. For $i=1$ in the prefix, $s\le n\le d-2$ at good positions, so the shift always applies when $g_0\ge2$. A later nonpivot has strictly larger minimum group. Earlier nonpivots agree by induction and pivot columns were removed.

At the target, the surviving terms have distinct $S$ and include at least the intervening pivots. All constant terms there have form (6). The equality is exactly (1). Hence the difference lies in $\mathcal D_E$ and agreement of $c_E$ gives equality of the entries. This proves the induction.

If $u=1$, the unique prefix nonpivot $h$ is at most $d$. All intermediate columns for a leading pivot before $h$ are pivots. Every subset therefore has independent restrictions, with no loss of positions. In group one only the full set of intermediate columns reaches the target, since $h-i-s=1$ there. No shift has group one, and all terms of larger groups have degrees at least $d$ even at bad positions. Pivot columns are uniform. Descending through the rows now uses (1) with no exceptions and the bounded color $c_0$. This recovers the prefix. If $u=0$ there are no entries to check here.

## 9. Recovering the terminal columns

Take $j>u$ in increasing order. The target is $h=d+j$ since all pivots precede it. Previous columns are entirely known. In group $j$ the auxiliary terms with index at most $j$ agree because they involve only columns through $d+j-1$. Those with larger index have degrees at least $dj+1$. A later main column has $g>j$ and degree at least $dj$ by (3). All terms on earlier columns agree, also when the test is dependent.

For this column use degree $dj-t$ in descending row order $t=d,\ldots,1$. Here $n=d-t$ and $g_0=j$. Any main term of this column with $g>j$ starts above the group. For $g=j$ no shift can occur because $i=1$ would require $s\ge d-1$ to reach that group. By (3), higher rows have strictly larger minimum degree, while lower rows are known and their complete contributions agree. Only $\rho=s$ on the target row reaches degree $dj-t$. Every such test is consistent at every position. The intervening pivots supply at least one constant term. All other constant terms have the same common-translation property (6). Thus (1) holds with no positions lost, irrespective of bad tests elsewhere. The bounded color $c_0$ recovers the entry.

All columns agree, so two spaces with the same final sum coincide. Equations (2) and (5) and the bounded functions of Section 3 have the claimed total cost. This completes the proposed proof.

## Verification and scope

The accompanying [independent checks](evidence.md) describe the coverage of the [finite test program](check-sharp.py) and distinguish these checks from the proof. The construction is an existence argument. In particular it uses a choice of right sides by counting, graph coloring on the field, and constants depending on the fixed dimensions. It gives no efficient search bound for numerical instances.
