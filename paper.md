# A sharp Weyl count for a flux pole anywhere in a rectangle

## 1. Statement

Let $\Omega$ be an open rectangle of side lengths $A\ge B>0$. Take any point in its interior and a real flux $\alpha$ in flux-quantum units. Use the Dirichlet Aharonov–Bohm Hamiltonian obtained by closing the magnetic energy on smooth functions compactly supported away from the pole, as in [Physics Commons PC-8671](https://openrsi.foundation/openrsi-physics/#commons/p/PC-8671).

**Theorem.** For every $E>0$, counting multiplicities, even the inclusive count obeys
$$
N_{\le}(E)<\frac{AB}{4\pi}E .
\tag{1}
$$
In particular for every $\gamma>0$,
$$
\sum_j(E-\lambda_j)_+^\gamma
< \frac{AB}{4\pi(\gamma+1)} E^{\gamma+1}.
$$
The same bounds hold for finitely many poles with arbitrary real fluxes on a common interior line parallel to a side of length $B$. For a square either side direction works. The magnetic potential in that case is the sum of the individual potentials. On an open subset of the rectangle, with Dirichlet conditions and the same potentials, the bounds with **the area of the enclosing rectangle** follow by extension by zero. No assertion with the area of that subset follows from this argument.

Earlier sharp counting results include the [centered disk](https://arxiv.org/abs/2311.14072) and [concentric annuli](https://arxiv.org/abs/2610.27707). The [sharp Berezin–Li–Yau result](https://arxiv.org/abs/2610.40223) applies on general domains at orders at least one. Here the pole can move freely inside a rectangle, including a square. The main device is a pair of opposite Robin conditions on a straight cut. Their randomization below is a deterministic averaging argument for a fixed operator.

## 2. Cutting and gauging

Scale lengths by $\sqrt E/\pi$, so the threshold is $\pi^2$ and the sides become
$$
a=A\sqrt E/\pi,\qquad b=B\sqrt E/\pi,\qquad a\ge b.
$$
This scaling uses the degree $-1$ homogeneity of each flux potential about its pole, with the pole positions scaled too. Cut through the poles into rectangles of widths $a_1,a_2>0$ with $a_1+a_2=a$ and common height $b$.

In each open piece the potential is the gradient of a smooth real function, since the piece is simply connected and contains no pole. Multiplying there by the negative phase of this primitive gauges away the potential. On test functions the two ordinary gradient integrals add to the magnetic energy and the two traces on the cut have equal absolute values almost everywhere. The functions vanish on the original exterior edges. These properties pass to the closed form domain, since the gauge map is an isometry for the energy plus squared norm into the direct sum of the two $H^1$ spaces, and the trace maps are continuous. In particular compactness of the rectangle Sobolev embeddings gives discreteness.

Add the boundary integrals of the squared trace on the cut with coefficients $\pi s$ and $-\pi s$, respectively, for any real $s$. They cancel on the image of the magnetic form. Dropping the gluing restriction and allowing the full direct sum with the exterior Dirichlet conditions gives a larger form domain. These Robin forms are closed and bounded below by the usual trace inequality, or by integrating the one-dimensional inequality $|v(l)|^2\le2\|v\|_2\|v'\|_2$ for $v(0)=0$ along each normal. By the variational principle the original strict count is at most the sum of the two strict counts for **every** $s$.

For $b<1$ the choice $s=0$ already gives zero count even at the threshold, by the transverse Dirichlet energy. Henceforth $b\ge1$.

## 3. Averaging the longitudinal count

Choose a symmetric real random variable $s$ with positive tail
$$
T(x)=\Pr(s>x)=
\min\left(\frac38,\ \max\left(0,\frac12-\frac2\pi\arctan\sqrt{x/R}\right)\right),
\qquad R=\frac32,\quad x\ge0.
\tag{2}
$$
This is decreasing and continuous on the positive half-line, with support bounded by $R$ and an atom of mass $1/4$ at zero. Use $s$ on one piece and $-s$ on the other. The marginal laws coincide.

On either piece let $l$ be its width and use the coordinate along the long direction starting from the exterior edge. For each transverse sine mode $j=1,2,\ldots$ one must count the negative directions of
$$
\int_0^l\!\big(|v'|^2-\pi^2[1-(j/b)^2]|v|^2\big)\,dx
+\pi s |v(l)|^2,\qquad v(0)=0 .
$$
Separation follows by the orthonormal sine expansion along the cut. For a prescribed value at $l$, subtract the solution of the zero-energy equation with that value and Dirichlet condition at zero, whenever unique. Integration by parts makes this a form-orthogonal splitting into the Dirichlet space at both ends and one boundary value.

For $j<b$ put $u=\sqrt{1-(j/b)^2}$. If $lu$ is not integral, the boundary solution is proportional to $\sin(\pi u x)$. Its contribution on the boundary value is $\pi(s+u\cot(\pi lu))$. The strict longitudinal count is therefore
$$
\lfloor lu\rfloor+\mathbf 1_{\{s<-u\cot(\pi lu)\}}.
$$
For $lu$ a positive integer the Dirichlet strict count is $lu-1$ and passing to a space of codimension one larger adds at most one. For $j>b$, with $v_0=\sqrt{(j/b)^2-1}$, the hyperbolic sine instead gives the single indicator $s<-v_0\coth(\pi l v_0)$ and hence mean at most $T(v_0)$. At $j=b$ the linear solution gives $s<-1/(\pi l)$ and the mean is at most $T(0)$.

### The rounding error

Put $d_u(x)=\arctan(u/x)/\pi$ for $x>0$. At a threshold $-x<0$ the fractional part of $lu$ is $d_u(x)$ and the indicator has mean $T(x)$. At $+x>0$ these become $1-d_u(x)$ and $1-T(x)$. At zero the strict indicator has mean $3/8$ and the fractional part is $1/2$. Thus an upper bound on the positive rounding error follows from a bound on $|d_u(x)-T(x)|$.

For $0<x<R$ direct maximization over $w>0$ gives
$$
\sup_{w>0}\big(d_w(x)-d_w(R)\big)
=\frac12-\frac2\pi\arctan\sqrt{x/R}.
$$
Indeed the derivative changes sign at $w=\sqrt{xR}$. Consequently $d_u(x)-T(x)\le\max(1/8,d_u(R))$, including the clipped part where $d_u(x)\le1/2$ and the range $x\ge R$.

For the other direction, $T(x)-d_u(x)$ is nonpositive when $u\ge U=R/(3\sqrt3)$. For $0<x<R$, put $y=\sqrt{x/R}$. The comparison before clipping is $\arctan(x/u)\le 2\arctan y$, which holds for
$$
u\ge R y(1-y^2)/2.
$$
The maximum of the right side is $U$. For fixed $x>0$, $T(x)-d_u(x)$ is convex in $u\ge0$ and at zero is at most $3/8$. The chord on $[0,U]$ yields $T(x)-d_u(x)\le(3/8)(1-u/U)_+$ for all $u\ge0$.

Define the continuous function on $y\ge0$
$$
h(y)=
\begin{cases}
\displaystyle\max\left\{\frac18,\frac{\arctan(u/R)}{\pi},
 \frac38(1-2\sqrt3\,u)\right\},\quad u=\sqrt{1-y^2},& y\le1,\\
T(\sqrt{y^2-1}),& y\ge1 .
\end{cases}
$$
The two pieces agree at one and $h(y)=0$ for $y\ge2$. The total size of its increases is at most $1/4$. Indeed on the first piece the maximum of the first two entries is nonincreasing and at least $1/8$. The third is increasing to $3/8$. The second piece is nonincreasing.

Writing $f(y)=\sqrt{(1-y^2)_+}$, averaging the two counts now proves
$$
N_{<}(E)\le a\sum_{j\ge1} f(j/b)+2\sum_{j\ge1} h(j/b).
\tag{3}
$$
The sums are locally finite and continuous in $b>0$. Taking the limit from higher energies gives the same inequality for $N_{\le}(E)$.

## 4. A scalar inequality

It suffices to prove, for every real $b\ge1$,
$$
 bD(b)>2\sum_{j\ge1} h(j/b),\qquad
 D(b)=\frac{\pi b}{4}-\sum_{j\ge1}f(j/b).
\tag{4}
$$
This makes $D(b)>0$, so $aD(b)\ge bD(b)$ and (3) gives $N_{\le}(E)<\pi ab/4$.

### The range from 81 to infinity

Let $n=\lfloor b\rfloor$ and $\delta=b-n$. On $[0,n/b]$ the trapezoidal rule underestimates the integral of the concave function $f$. On the remaining interval up to one we have $f(y)\ge\sqrt{1+n/b}\sqrt{1-y}$. Since $\int_0^1 f=\pi/4$,
$$
D(b)\ge\frac12+\left(\frac{2\delta}3-\frac12\right) f(n/b)
\ge\frac12-\frac{6}{25\sqrt b}.
$$
In the last step use $f(n/b)\le\sqrt{2\delta/b}$ when the multiplier is negative. The maximum of $(1/2-2\delta/3)\sqrt{2\delta}$ is $\sqrt2/6<6/25$.

The [integer certificate](verify.py) proves $\int_0^2 h(y)\,dy<29/125$. For a right-endpoint sum the excess over the integral on each mesh cell of length $1/b$ is at most that length times the positive variation in the cell. Hence
$$
\frac2b\sum_{j\ge1} h(j/b)<2\left(\frac{29}{125}+\frac1{4b}\right).
$$
At $b=81$ the right side is below $1/2-6/(25\sqrt{81})$, and the comparison improves with $b$.

### Integer certificate for the integral and the remaining compact interval

The following explains all enclosures in [verify.py](verify.py). The script uses integer operations, rational comparisons and the integer square root. No floating-point approximation or untested gap between samples is used.

* A lower bound $\pi_-=3141592653/10^9$ follows from $\pi=16\arctan(1/5)-4\arctan(1/239)$ and the indicated alternating sums. The identity follows from the tangent addition formula with both angles in the principal range.
* For $x\ge0$ use
$$
\arctan(x)\le x\frac{15+4x^2}{15+9x^2}.
$$
Indeed apply Jensen's inequality for $z\mapsto1/(1+x^2z)$ under density $3t^2$ on $[0,1]$ to $\int_0^1 t^2/(1+x^2t^2)\,dt$, then subtract $x^3$ times that integral from $x$. To bound $T(v)$, if $y=\sqrt{v/R}<1$ the unclipped expression is $2\arctan((1-y)/(1+y))/\pi$. For the linear entry of $h$ replace $2\sqrt3$ by the smaller $173/50$.
* Every stored bound is in units of $10^{-9}$. The function called root returns the floor of $10^9\sqrt{p/q}$ by integer square root. Adding one to the floor gives an upper enclosure. Upper rational ratios use integer ceilings. For $y\le1$ the arctangent entry of $h$ uses an upper bound on $u$ and the linear entry uses a lower bound. For $y\ge1$ the tail uses a lower bound on $v=\sqrt{y^2-1}$ and then on $\sqrt{v/R}$.
* For the integral, bound $h$ above on every interval of length $1/2048$ on both $[0,1]$ and $[1,2]$ using the monotonicity of each entry. The upper sum is $473586604447/2048000000000<29/125$.
* For each $n=1,\ldots,80$ start with the closed interval $[n,n+1]$. On a subinterval $[L,H]$ use
$$
 bD(b)\ge \pi_- L^2/4-\sum_{j=1}^n\sqrt{H^2-j^2}.
$$
For $j\le n$, $\sqrt{1-(j/b)^2}$ increases with $b$, so both needed bounds come from the endpoints. For $j\ge n+1$, $\sqrt{(j/b)^2-1}$ decreases and its lower bound comes from $H$. Indices above $2(n+1)$ contribute zero. Both endpoint formulas are valid at equality $j=b$. Each interval is accepted only if the resulting lower bound for (4)'s left side strictly exceeds the upper bound for its right side. Otherwise bisect and verify both children. The script fails if it runs out of dyadic precision. It certifies the full interval in 4,578 accepted pieces. The [recorded output](check_output.txt) includes the narrowest accepted width and the smallest certified margin.

This proves (4) and hence (1). Finally, for $\gamma>0$ integrate the strict count against $\gamma(E-t)^{\gamma-1}$ for $0<t<E$ to get the claimed Riesz-mean bound.

## 5. A consequence for right triangles

Take the triangle with vertices $(0,0),(A,0),(0,B)$, where $A\ge B$. For any finite set of interior poles on $x=A/2$, the same strict estimates hold with the **triangle's area** $AB/2$. Indeed, rotate a copy by a half-turn about $(A/2,B/2)$ and include the corresponding rotated poles and fluxes. The two triangles fill the rectangle up to the diagonal, with every pole on the same permitted cut. On each triangle the potentials of the poles in the other triangle are smooth gradients and can be removed by a gauge. Imposing an extra Dirichlet condition on the diagonal therefore gives two copies of the original spectrum. Their combined count is at most the rectangle's count by the variational principle. Divide by two and integrate as above. This argument requires the indicated location of the poles.
