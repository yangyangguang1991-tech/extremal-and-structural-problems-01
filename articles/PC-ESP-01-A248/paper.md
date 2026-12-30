# Straight paths in a second four-qubit family and connections by two segments

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A248

For the four-qubit phase table labeled 159 we find all three straight directions, give the local manifold and verify the interpolation in [Pauwels and Gisin, Appendix D](https://arxiv.org/pdf/2607.16020v2#page=9) exactly. Allowing zero radius puts the two published curves in one path component. For the specified endpoints two straight segments are necessary and sufficient within the zero-radius set. A single straight segment joins them if the radius may become positive in the interior. With positive radius throughout, the two curves cannot be joined in the fixed coordinates.

## The measurement model

Use the circuit of [Pauwels and Gisin, equations (2) and (3)](https://arxiv.org/pdf/2607.16020v2#page=2). A real phase table $f$ on $\{0,1\}^n$ acts diagonally by $D_f|z\rangle=i^{f(z)}|z\rangle$, with $i^u=\exp(i\pi u/2)$. Form the seed

$$
 |\psi_f\rangle=S H_n D_f |+\rangle^{\otimes n},
 \qquad S=\operatorname{CNOT}_{2\to1}\cdots\operatorname{CNOT}_{n\to n-1}.
$$

The rightmost factor acts first, $H_n$ is a Hadamard on the last site and $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$. The measurement is the orbit under

$$
 \mathcal G_n=\langle Z_j Z_{j+1}\ (1\le j<n),\ X^{\otimes n}\rangle .
$$

Conjugation back through $SH_n$ gives the individual $Z_j$, since $S$ replaces the bits by their suffix parities. Equal input moduli make the orbit orthonormal by character orthogonality. Each site sees all four Pauli actions modulo scalar phase, so the three Bloch coordinates admit all even sign flips. The condition that all $3n$ coordinates have the same absolute value gives regular tetrahedra of common radius when nonzero. We also allow the limiting case when every one-site marginal is $I/2$. All site labels and Pauli axes are fixed. Overall phase is removed by setting $f(0)=0$.

## The second four-qubit point

Use lexicographic order $0000,\ldots,1111$ and quarter turns modulo four. A line means the projection of a real affine phase table to the phase torus. The starting table from equation (D2) is

$$
 f=(0,0,0,3,0,0,1,0,0,0,0,2,0,1,3,3).
$$

Pulling a one-site observable $P$ back through the CNOT chain and $H_4$ gives $i^\ell X^m Z^n$, with $n$ here a mask. Thus

$$
 M_P(h)=\frac1{16}\sum_{z=0}^{15}
 i^{\ell+2(n\cdot z)+h_z-h_{z\oplus m}} .
$$

The bit scalar product is binary. Applying $Y=iXZ$ gives the following triples $(m,n,\ell)$, with superscripts denoting the signs $\sigma_P$ of the components at $f$,

$$
 \begin{array}{c|ccc}
 &X&Y&Z\\ \hline
 1&(8,0,0)^+&(9,14,1)^-&(1,14,0)^-\\
 2&(12,0,0)^+&(13,6,1)^+&(1,6,0)^+\\
 3&(6,0,0)^+&(7,2,1)^-&(1,2,0)^+\\
 4&(2,1,0)^+&(3,1,3)^+&(1,0,0)^+
 \end{array}
$$

Direct summation gives $M_P(f)=3\sigma_P/8$. In fact the common absolute value $t$ at any regular point cannot exceed $3/8$. Choose signs $\epsilon_j$ for the four $Z$ components to make them nonnegative. Pairing the last bit gives

$$
 4t=\frac18\sum_{z\ {\rm even}}
       \left(\sum_{j=1}^4\epsilon_j(-1)^{n_j\cdot z}\right)
       \cos\big(\pi(h_z-h_{z+1})/2\big).
$$

On the eight even words the first three characters are independent signs and the fourth is constant. The mean absolute value of their signed sum is $3/2$. This proves the bound. See [companion note PC-ESP-01-A247](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A247/paper.md) for general dimensions.

## A local chart

Write $h=f+(2/\pi)V$ with radian increments. Restrict temporarily to

$$
 V=(0,d,a,a,0,d,b,b,c,e,0,d,m,m,d,0),
$$

where $m$ denotes an angle. Pairing each edge with its reverse gives the signed values $8\sigma_P M_P$ in site order as $(A,B,C),(A,B,C),(B,A,C),(A,B,C)$, where

$$
 \begin{aligned}
 A&=\cos c+\cos(d-e)+\cos a+\cos m-\cos(b-d)\\
  &\quad-\sin(a-d)+\sin(d-m)-\sin b,\\
 B&=\cos a+\cos m+\cos(b-d)-\sin e\\
  &\quad+\sin(d-c)+\sin(a-d)-\sin(d-m)-\sin b,\\
 C&=\cos(c-e)+2\cos d .
 \end{aligned}
$$

The derivative of $(A-C,B-C)$ in $(a,b)$ at zero has rows $(-1,-1),(1,-1)$, so $c,e,m,d$ are local analytic coordinates by the implicit function theorem.

To prove local completeness, in the full space the signed derivative rows in radian increments are

$$
 R_{P,j}=-\sigma_P\sin\!\left(\frac\pi2
       (\ell+2(n\cdot j)+f_j-f_{j\oplus m})\right),\quad j=1,\ldots,15 .
$$

Here $m$ is again the flip. Order by site, then $X,Y,Z$, subtract the first row from the other eleven and take columns $1,2,3,4,5,6,7,10,11,12,15$. The determinant is $-224$. Nearby all signs are fixed, so the full comparison defines a four-dimensional manifold. The chart maps into it with injective derivative between equal-dimensional tangent spaces, hence covers a neighborhood. There the radius is $\sqrt3(\cos(c-e)+2\cos d)/8$, maximized precisely at $c=e,d=0$. The maximizing locus is a smooth surface with negative definite transverse Hessian.

## Classification of straight directions

For $h=f+(2t/\pi)V$, the squared component equalities on any open interval extend to every real $t$ by analyticity. Near zero the signs are fixed. Thus the signed equalities hold identically. The tangent vector has the displayed six-angle form. Use $C_a=\cos(at)$ and $S_a=\sin(at)$. The even parts of $A-B$ and $B-C$ give

$$
 C_c+C_{d-e}=2C_{b-d},\qquad C_a+C_m+C_{b-d}=C_{c-e}+2C_d .
$$

By independence of distinct nonnegative cosine frequencies,

$$
 |c|=|d-e|=|b-d|,\qquad
 \{|a|,|m|,|b-d|\}=\{|c-e|,|d|,|d|\}
$$

as multisets. The odd part of $A+B$ and that of $A$ give

$$
 S_{-e}+S_{d-c}=2S_b,\qquad -S_{a-d}+S_{d-m}-S_b=0.
$$

If $b\ne0$, independence of the positive sine frequencies forces $-e=d-c=b$, whence $|d-b|=|d+b|$ and $d=0$. Then $c=e=-b$ and the second cosine identity forces $b=0$, a contradiction. Thus $b=0$, $c+e=d$ and $a+m=2d$. Either $c=d,e=0,a=m=d$ or $c=-d,e=2d$ and $(a,m)$ is $(-d,3d)$ or $(3d,-d)$. The only solution at $d=0$ is zero. Substituting after normalization gives

$$
 \begin{array}{c|rrrrrr|c}
 &a&b&c&d&e&m&A=B=C\\ \hline
 V_0&1&0&1&1&0&1&3\cos t\\
 V_1&-1&0&-1&1&2&3&2\cos t+\cos(3t)\\
 V_2&3&0&-1&1&2&-1&2\cos t+\cos(3t)
 \end{array}
$$

The printed real lift in equation (D3) is $g_{159}=f+(2/3)V_1$. The parameter in (D4) is therefore $t=\pi(1-\tau)/3$. The radius $\sqrt3\cos t(4\cos^2t-1)/8$ increases strictly from zero to $3\sqrt3/8$ as $\tau$ goes from zero to one. This establishes the reported numerical interpolation.

## Connecting the two curves

The even family in Theorem 2 is $E+t\phi$ in quarter turns for $0\le t\le1$, with $E_z=\max(0,\operatorname{wt}(z)-1)$ and $\phi_z=\mathbf1_{\{z\ne0,\ z_2=0\}}$. Its zero-radius endpoint is $U=E+\phi$. Go from $g_{159}$ to $f$ along (D4) and from $f$ to $V=f-V_0$ along $f-tV_0$, where the radius is $3\sqrt3\cos(\pi t/2)/8$. The next two segments have radius zero throughout,

$$
 \begin{aligned}
 W_1&=(0,0,0,2,2,0,0,0,2,0,0,0,0,0,0,2),\\
 W_2&=(0,-2,-2,-2,-2,-2,0,2,0,2,-2,-2,-2,-2,0,-2),\\
 h_1(t)&=V+tW_1,\qquad h_2(t)=V+W_1+tW_2,\qquad 0\le t\le1.
 \end{aligned}
$$

We have $V+W_1+W_2\equiv U$ modulo four. For each start $a$ and displacement $w$ the exact test groups the sixteen summands by $k=w_z-w_{z\oplus m}$. For each $k\in\{-4,-2,0,2,4\}$ and every Pauli row the sum of $i^{\ell+2(n\cdot z)+a_z-a_{z\oplus m}}$ in that group vanishes. This proves the identities on the full segments.

In fact there is no single straight segment of zero radius from this $V$ to $U$. All differences $U_j-V_j$ are even. After fixing the global phase, any lift has midpoint

$$
 h=(U+V)/2+2s\pmod4,\qquad s_0=0,\quad s_j\in\{0,1\}.
$$

For each of these $32768$ tables form the unnormalized output amplitudes $y_b=i^{h_k}+(-1)^{b_4}i^{h_{k+1}}$, with $k$ the word $(b_1\oplus b_2,b_2\oplus b_3,b_3\oplus b_4,0)$. For each bit mask $m=8,4,2,1$ sum $\bar y_b y_{b+m}$ and $|y_b|^2-|y_{b+m}|^2$ over words with bit $m$ clear. The number of tables for which both sums vanish at all sites is zero. These are Gaussian integer tests. Thus two segments are minimal for this pair in the zero-radius set. The restriction is essential. Take the unreduced lift $V=f-V_0$ and the displayed lift $U=E+\phi$. For $L(t)=V+t(U-V)$ the radius is $\sqrt3\sin(\pi t)/4$ on $0\le t\le1$. Indeed $D=(U-V)/2=(0,1,1,0,0,1,0,1,1,1,1,1,1,1,0,0)$. Group the sixteen terms in $16M_P$ by $k=D_z-D_{z\oplus m}$. At $V$ the sums in groups $k=-1,0,1$ are $(2i,0,-2i)$ in every row except $X_3$, where all signs reverse. Multiplication by $e^{i\pi kt}$ gives the stated formula and a single straight path with positive interior radius.

In contrast, the positive-radius portions of the two published paths have opposite signs of $Y_1$ in the fixed axes, as seen at $E$ and $f$. A sign change along any continuous regular path forces all components to vanish simultaneously. No classification modulo local unitaries or of all connected components is implied.

## Reproduction

Run **node 150B-verify.cjs** from the code directory for the complete Fourier coefficient comparisons, the original line and the rank modulo 1009. Run **python -B midpoint.py** for the midpoint exhaustion using direct circuit amplitudes and the exact determinant $-224$. Both use standard libraries. The analytic separation of frequencies proves that no directions through $f$ were missed.
