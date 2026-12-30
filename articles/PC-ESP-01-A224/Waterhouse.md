# What the planar equality theorem implies for the derivative form

[Article](paper.md)

William C. Waterhouse, [The absolute-value estimate for symmetric multilinear forms](https://doi.org/10.1016/0024-3795%2890%2990284-J), Linear Algebra and its Applications 128 (1990), 97–105. The nine-page copy used here has SHA-256 digest 62fc25d6e41d1a498ede062ac55fb4b45e2d6835481d8a9d984131985a695b72. The typeset pages were inspected directly because the embedded character recognition corrupts some symbols.

## Source and scope

* Page 97 states Theorem 1 for a real symmetric multilinear form on Euclidean space. The supremum of its absolute value on tuples of unit vectors is attained on the diagonal. The author explicitly identifies this inequality as known.
* Page 98 defines an equality plane using the global maximum. Theorem 2 gives the plane condition when equality is achieved on a tuple spanning two dimensions. Theorem 3 concerns spans of dimension greater than two. The latter is unnecessary for the application here.
* Page 99 describes earlier arguments, including those of van der Corput and Schaake, Kellogg and Bousfield. Section 3 introduces a complex unit phase to describe the possible rotations of an equality plane.
* On page 100 Lemmas 5 and 6 prove the planar assertion. The proof freezes one argument in a maximizing tuple. After subtracting the phase model, symmetry leaves only a multiple of the product of the second coordinates. Lemma 5 excludes this remainder. Page 101 completes the deduction for higher ambient dimension and discusses a derivative inequality.
* Pages 102–104 study ternary cubics in Propositions 7 and 8 and finish Theorem 3. The references end on page 105. None of these higher-dimensional reductions is required for the derivative form in A224.

## Direct application of the source

For $n\ge2$ and derivative order $r\ge0$ write $m=2n$. The expression
$$
 T(v_1,\ldots,v_m)=\left.\frac{d^r}{dx^r}
 \prod_{j=1}^{m}\big(a_j\cos(x/2)+b_j\sin(x/2)\big)\right|_{x=0},
 \qquad v_j=(a_j,b_j)
$$
is a symmetric real multilinear form on the plane. For $v_j=(\cos\theta_j,\sin\theta_j)$ it is exactly the derivative in the article. Sign reversal of one argument shows that the positive maximum is the maximum absolute value.

If some maximizing tuple were nonparallel, Lemma 6 and Theorem 2 would make the entire plane an equality plane. After an orthogonal change of coordinates the diagonal on the unit circle would have just the two frequencies $\pm 2n$. A rotation changes their phases and a reflection interchanges them.

On the actual diagonal, setting every $\theta_j=\theta$ gives
$$
  T(v,\ldots,v)=2^{-2n}\sum_{j=-n}^n
     \binom{2n}{n-j}(ij)^r e^{-2ij\theta}.
$$
Use the convention that the zeroth power is one. The $j=n-1$ coefficient is nonzero for every $r\ge0$ because $n\ge2$. This proves both that the form is nonzero and that its restriction has a frequency other than $\pm 2n$. The contradiction forces parallelism.

The paper in this directory also gives a direct two-vector perturbation proof. It uses the same planar conclusion. The attribution is to the planar equality result and does not claim that Waterhouse studied the small-exponent extremizer problem. No source PDF is included.
