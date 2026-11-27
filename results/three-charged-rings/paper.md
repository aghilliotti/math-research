# A twist transition for three charged rings on a sphere

*Public research draft, 26 November 2026*

**Abstract.** Three regular $m$-gons of unit charges lie at heights $-h,0,h$ on the unit sphere and may rotate independently about the vertical axis. For each $m$, there is a unique height at which the minimizing outer phases coalesce. The threshold is asymptotic to $c_*/m$, where $1.3114185<c_*<1.3114187$. For each fixed $m\ge2$ and sufficiently small $h>0$, allowing the charges to move individually along their latitudes preserves local minimality but lowers the global minimum.

## 1. Introduction and statement

Two regular rings can minimize their Coulomb interaction by staggering their vertices by a half-step. With three rings this prescription cannot hold for all three pairs: staggering both outer rings against the middle one aligns the outer pair. The preferred compromise depends on the separation between the rings.

The two-ring rule follows from the positive integral formula for regular polygon potentials in Bilogliadov [1]. Angular inequalities for pairs of regular polygons also occur in the work of Ferrario and Portaluri [2] and Yu and Zhang [3]. Khimshiashvili, Panina and Siersma [4] obtain a pitchfork bifurcation for three charges on concentric planar circles by varying the charge strengths. Here the charges are equal and the parameter is the latitude separation.

Put three regular $m$-gons of unit charges at heights $-h,0,h$ on the unit sphere, with $m\ge1$ and $0<h<1$. A $1$-gon is a single charge. Each polygon may rotate about the vertical axis, but its vertices remain equally spaced. The energy is the sum of $1/d$ over unordered pairs, where $d$ is Euclidean distance.

**Theorem 1.** *For each $m$ there is a unique $h_m\in(0,1)$ with the following property. At $h\ge h_m$, the outer rings align and each is staggered by $\pi/m$ from the middle ring. At $h<h_m$, the two outer phases lie on opposite sides of the staggered phase, at equal offsets. The separation is unique, modulo the ring periods, common rotation and exchange of the outer phases. In particular,*

$$
h_1=\sqrt{3}/2,\qquad h_2=(1+3\sqrt{2})^{-1/3}\approx 0.575639.
$$

## 2. Reduction to one variable

For two rings at distinct heights $z,w$, the squared pair distance is $A-B\cos\theta$ for angular difference $\theta$, where

$$
A=2(1-zw),\qquad B=2\sqrt{(1-z^2)(1-w^2)},\qquad A>B>0.
$$

Each of the $m$ angular differences occurs $m$ times. Put $c=\cos(m\theta)$, where now $\theta$ is the twist between the rings. The cosines $x_j=\cos(\theta+2\pi j/m)$ are the roots, with multiplicity, of $T_m(x)-c$, where $T_m$ is the Chebyshev polynomial. From the logarithmic derivative of that polynomial and the identity $v^{-1/2}=\pi^{-1}\int_0^\infty t^{-1/2}/(v+t)\,\mathrm{d}t$ for $v>0$, the cross energy as a function of $c$ is

$$
W_{A,B}(c)=\frac{m}{\pi\sqrt B}\int_{A/B}^{\infty}
    \frac{T_m'(u)}{T_m(u)-c}\frac{\mathrm{d}u}{\sqrt{u-A/B}}.
 \tag{1}
$$

For $u>1$, $T_m(u)>1$ and $T_m'(u)>0$. Differentiating the integral gives $W'>0$ and $W''>0$ on $[-1,1]$. The fixed lower limit exceeds $1$, and the differentiated integrands are integrable at both limits. Within-ring terms do not depend on twist.

Fix the middle phase at $0$ and use scaled outer phases $\alpha,\beta$ (each $m$ times the physical angle). Let $W_a$ denote an adjacent-pair energy and $W_o$ the outer-pair energy. If the minor gap is $\delta\in[0,\pi]$, put $x=\cos(\delta/2)$. The cosine sum is at least $-2x$, attained by placing the midpoint of a shortest arc at $\pi$. Jensen’s inequality and monotonicity give

$$
E_{\mathrm{cross}}\ge F_h(x):=2W_a(-x)+W_o(2x^2-1).
 \tag{2}
$$

Equality holds at $(\alpha,\beta)=(\pi-\arccos x,\pi+\arccos x)$. The term $2W_a(-x)$ is strictly convex, and the term $W_o(2x^2-1)$ is convex because $W_o$ is increasing and convex. Since $F_h'(0)=-2W_a'(0)<0$, the minimizer has $x>0$. At such $x$ the cosine-sum bound forces the midpoint to be $\pi$. Thus the remaining question is the sign of $F_h'(1)$: the minimizer is $x=1$ if and only if $W_o'(1)/W_a'(-1)\le 1/2$. Otherwise it is interior.

## 3. Monotonicity of the threshold ratio

Write $a=(1-h^2)^{-1/2}>1$ and $T=T_m$. In (1), the adjacent parameters satisfy $A/B=a$, while the outer parameters give $A/B=2a^2-1$. The quotient of the outer and adjacent prefactors is $\sqrt a$. Write

$$
H(s)=\frac{T'(s)}{(T(s)+1)^2},
 \qquad
 R(a,t)=\frac{T(at)}{(T(at)-1)^2\sqrt{2(t+1)}} .
$$

The outer integral for $W_o'(1)$ permits the substitution $u=2s^2-1$. Using $T(2s^2-1)=2T(s)^2-1$, its rational factor times $\mathrm{d}u$ becomes

$$
\frac{T(s)T'(s)}{(T(s)^2-1)^2}\,\mathrm{d}s
 = H(s)\frac{T(s)}{(T(s)-1)^2}\,\mathrm{d}s .
$$

Also $u-(2a^2-1)=2(s-a)(s+a)$. Then set $s=at$ in both integrals to obtain

$$
\rho(a):=\frac{W_o'(1)}{W_a'(-1)}
 =\frac{\displaystyle\int_1^\infty R(a,t)\,(t-1)^{-1/2}H(at)\,\mathrm{d}t}
        {\displaystyle\int_1^\infty (t-1)^{-1/2}H(at)\,\mathrm{d}t}.
 \tag{3}
$$

Indeed, the numerator's measure $\mathrm{d}s/\sqrt{2(s-a)(s+a)}$ is unchanged by $s=at$, whereas the denominator's measure $\mathrm{d}s/\sqrt{s-a}$ acquires a factor $\sqrt a$. This cancels the quotient of the prefactors in (1).

Assume $m\ge2$. By Lemma 1, $\log H(e^v)$ is convex, so $q(t)=H(a_2t)/H(a_1t)$ is nondecreasing when $a_2>a_1>1$. Let $\mathbb E_i$ denote expectation under the normalized density in (3) at $a_i$. If $g$ decreases in $t$, then $\mathbb E_2 g=\mathbb E_1(gq)/\mathbb E_1q\le\mathbb E_1g$. Indeed, the covariance is half the expectation of $(g(X)-g(Y))(q(X)-q(Y))$ for independent $X,Y$ with the first density. Taking $g(t)=R(a_2,t)$ gives $\mathbb E_2 R(a_2,t)\le \mathbb E_1 R(a_2,t)<\mathbb E_1 R(a_1,t)$, since $R$ decreases strictly in both variables. The second inequality is strict even if the density does not change.

At $a\downarrow1$ the denominator has a finite positive limit. Here $H$ is continuous and positive near $1$ and decays as $O(s^{-m-1})$ at infinity. Near $t=1$, $T(at)-1$ is comparable to $(a-1)+(t-1)$ when $a$ is close to $1$, so the numerator is bounded below by a positive constant times $(a-1)^{-3/2}$ (integrate over $0<t-1<a-1$). Thus $\rho(a)\to\infty$. At $a\to\infty$, $\rho(a)\le R(a,1)\to0$. Local domination in (3) gives continuity for $a>1$. Since $a$ increases with $h$, there is exactly one crossing of $\rho=1/2$.

## 4. Explicit small-ring thresholds

For $m=1$, with $r=\sqrt{1-h^2}$, direct differentiation gives $\rho=r/[2(1-r)]^{3/2}$. This is strictly decreasing as $h$ grows and equals $1/2$ at $r=1/2$.

For $m=2$, the pair energy in the physical angle is

$$
2(A-B\cos\theta)^{-1/2}+2(A+B\cos\theta)^{-1/2}.
$$

Its adjacent curvature at $\pi/2$ is $p=3(1-h^2)/\sqrt2$. The outer-pair curvature at $0$ is $q=(1-h^2)(1-h^{-3})/4$. By the chain rule $F_h'(1)=-(p+2q)/2$, so $F_h'(1)=0$ exactly when $h^{-3}=1+3\sqrt2$. Strict convexity settles the equality case without relying on nonzero curvature of the two-angle energy.

## 5. The Chebyshev log-convexity lemma

**Lemma 1.** For integer $m\ge 2$ and $H(s)=T_m'(s)/(T_m(s)+1)^2$, the function $v\mapsto\log H(e^v)$ is convex for $v>0$.

*Even $m$.* The roots of $T_m(s)+1$ lie in $(-1,1)$ and occur in pairs $d,-d$, counting multiplicities; zeros at $0$ may be paired. Consequently $1/(T_m(s)+1)$ is a positive constant times a product of factors $(s^2-d^2)^{-1}$, with one factor per pair. Expanding gives a convergent nonnegative power series in $s^{-1}$ for $s>1$. Its negative derivative is $H(s)$, also a series of nonnegative coefficients in $s^{-1}$. Substituting $s=e^v$ makes this a positive sum of exponentials. The logarithm is convex by Hölder’s inequality (or the variance formula for the second derivative).

*Odd $m\ge3$.* Put $d_j=\cos(j\pi/m)$ for $1\le j<m$. The roots of $T_m+1$ are $-1$ once and the odd-indexed $d_j$ twice. The roots of $T_m'$ are all $d_j$ once. Even-indexed roots are the negatives of the odd-indexed ones, so, up to a positive factor,

$$
H(s)=\frac{\prod_{j\ \mathrm{odd}}(s+d_j)}
 {(s+1)^2\prod_{j\ \mathrm{odd}}(s-d_j)^3}.
$$

The sum of the roots of $T_m+1$ is zero, hence $\sum_{j\ \mathrm{odd}}d_j=1/2$. With $D=s\,\mathrm{d}/\mathrm{d}s$, differentiation gives

$$
\frac{D^2\log H(s)}s=\sum_{j\ \mathrm{odd}} A_s(d_j)-\frac{2}{(s+1)^2},
 \qquad
 A_s(d)=d\!\left[\frac{3}{(s-d)^2}+\frac{1}{(s+d)^2}\right].
$$

Let $C_s(d)=A_s(d)-4d/s^2$. Expanding the two denominators gives $C_s(d)=\sum_{k\ge1}(k+1)(3+(-1)^k)d^{k+1}/s^{k+2}$, so $C_s$ increases on $[0,1]$. Furthermore,

$$
C_s(p)+C_s(-p)=2p\big[(s-p)^{-2}-(s+p)^{-2}\big]\ge0
 \qquad(0\le p\le1).
$$

Each negative odd-indexed $d_j$ pairs with the distinct positive odd-indexed $d_{m-j-1}>|d_j|$. Unpaired positive terms are nonnegative. It follows that $\sum C_s(d_j)\ge0$ and that $D^2\log H(s)/s\ge 2/s^2-2/(s+1)^2>0$. This proves the lemma and completes the theorem.

## 6. Asymptotics of the threshold

**Theorem 2.** *As $m\to\infty$, $m h_m\to c_*$, where $1.3114185<c_*<1.3114187$.*

Let $f_{A,B}(t)=(A-B\cos t)^{-1/2}$, and use the subscripts $a,o$ for adjacent and outer pair parameters. Divide the Hessian eigenvalue of the unit antisymmetric twist direction by the common multiplicity $m$:
$$
Q_m(h)=\sum_{j=0}^{m-1} f_a''\!\left(\frac{(2j+1)\pi}{m}\right)
       +2\sum_{j=0}^{m-1} f_o''\!\left(\frac{2j\pi}{m}\right).
$$
By the chain rule in (2), the unscaled curvature is $m Q_m=m^2[W_a'(-1)-2W_o'(1)]$. Thus $Q_m$ is negative below its unique zero $h_m$ and positive above.

Fix $c>0$ and put $h=c/m$. Use centered physical angles $t\in[-\pi,\pi)$, so $q=mt$ runs over subsets of the fixed staggered or aligned grids. For fixed $q$, $m^2(A-B\cos(q/m))\to d^2+q^2$, with $d=c$ for an adjacent pair and $d=2c$ for the outer pair. Also $mB\sin(q/m)\to2q$ and $B\cos(q/m)\to2$. With $D=A-B\cos t$,
$$
f''=\frac{3(D')^2}{4D^{5/2}}-\frac{D''}{2D^{3/2}},
\qquad
m^{-3} f''(q/m)\longrightarrow K(q,d)=\frac{2q^2-d^2}{(q^2+d^2)^{5/2}} .
$$
For large enough $m$, $B$ is bounded above and away from zero. The identities $A_a-B_a=2(1-\sqrt{1-h^2})\ge h^2$ and $A_o-B_o=4h^2$, together with $1-\cos t\ge2t^2/\pi^2$ and $|\sin t|\le |t|$, give $m^2D\ge C(c^2+q^2)$ and $|mD'|\le C'|q|$. Hence $m^{-3}|f''(q/m)|\le C_c(1+|q|)^{-3}$. Extend each finite sum by zero outside its centered grid. Dominated convergence gives
$$
m^{-3}Q_m(c/m)\longrightarrow
L(c)=-\frac1{4c^3}+\sum_{k=1}^{\infty}\left[2K((2k-1)\pi,c)+4K(2k\pi,2c)\right].
$$

On $1.30\le c\le1.32$, termwise differentiation is justified by a summable $|q|^{-5}$ bound. For each noncentral term, $\partial_d K(q,d)=3d(d^2-4q^2)/(q^2+d^2)^{7/2}$ has magnitude at most $12d/|q|^5$ here. Using $\sum_{k\ge1}k^{-5}<1.25$ and $(2k-1)\ge k$ gives
$$
L'(c)\ge \frac{3}{4(1.32)^4}
-\frac{24(1.32)(1.25)}{\pi^5}
-\frac{192(1.32)(1.25)}{(2\pi)^5}>0.085.
$$
The interval calculation in Appendix A gives opposite signs at $1.3114185$ and $1.3114187$. There is exactly one root $c_*$ in that bracket. At any two nearby points on opposite sides of it, the corresponding finite scaled curvatures eventually have the same opposite signs. As each finite curvature has just one zero, those points trap $m h_m$ and prove convergence. No claim about zeros of $L$ elsewhere is needed.

Each omitted absolute contribution is bounded using $|K(q,d)|\le2/|q|^3$. With cutoff $N$, the omitted tail is at most $6/(\pi^3N^2)$. In particular, the bound is less than $7.741\times10^{-9}$ for $N=5000$. The interval calculations in Appendix A enclose $\pi$ and the square roots, and treat the bracket endpoints as exact decimals.

## 7. Independent motion along the latitudes

The constraint that each ring is a regular polygon is essential for global minimality, even if all particles are kept at their original heights.

**Theorem 3.** *Fix $m\ge2$. For all sufficiently small $h>0$, the rigid minimizing configuration is a strict local minimum modulo common rotation when the charges are allowed independent angular motion. It is not a global minimum in that larger class. The smallness condition on $h$ may depend on $m$.*

Write $N=3m$ and $\varepsilon=h^2$. At $\varepsilon=0$, take the regular $N$-gon and label its vertices $s_j=(0,-1,+1)$ periodically, anticipating heights $s_jh$. The rigid arrangement at that polygon has reduced coordinate $x=1/2$. It is stationary in all angular variables by cyclic symmetry. Every pair has strictly positive angular curvature, since the second derivative of $1/(2\sin(\theta/2))$ is $(1+\cos^2(\theta/2))/(8\sin^3(\theta/2))$ for $0<\theta<2\pi$. The angular Hessian is therefore a weighted complete-graph Laplacian with positive weights and only the common-rotation null mode.

In a neighborhood of $x=1/2$ and $\varepsilon=0$, all squared distances are positive and smooth in $(x,\varepsilon)$. The derivative of the angular path with respect to $x$ is not a common rotation. At this stationary polygon the second derivative along the path is therefore the angular Hessian evaluated on its tangent, and is positive. The implicit function theorem yields a smooth stationary branch $x(\varepsilon)=1/2+O(\varepsilon)$. For small positive $\varepsilon$ it is the rigid global minimum by the strict convexity of (2). Cyclic symmetry ensures that each particle's torque equals the torque of its ring divided by $m$, so every torque vanishes at this branch. Positivity of all angular pair curvatures persists by continuity, proving strict local minimality modulo rotation even without rigidity.

For a competitor, keep the $N$ equally spaced azimuths, but relabel indices $1,2,3$ (starting at index zero) from $(-1,+1,0)$ to $(0,-1,+1)$. The three label counts are preserved; write $\delta=(1,-2,1)$ on these indices for the change and zero elsewhere. At a fixed angular gap $\theta$, the first squared-distance derivative at $\varepsilon=0$ is
$$
 (s_i^2+s_j^2)\cos\theta-2s_i s_j .
$$
The squared-label contribution to the energy derivative cancels in the comparison: all regular polygon vertices have the same gap profile, and the relabeling preserves $\sum s_j^2$. The rigid optimizer's own phase correction contributes zero at first order by stationarity. With $w_j=(2\sin(\pi j/N))^{-3}$, the remaining energy derivative is the change in $\sum_{i<j} w_{j-i}s_i s_j$.

The original sequence $s$ is a real Fourier mode of frequency $m$, with symmetric circular convolution eigenvalue $\lambda=\sum_{j=1}^{N-1}w_j\cos(2\pi j/3)$. Thus the derivative of competitor energy minus optimized rigid energy equals
$$
 \delta\cdot(\lambda s)+\sum_{i<j}w_{j-i}\delta_i\delta_j
 =-3\lambda-4w_1+w_2.
$$
The weights decrease for $1\le j\le N/2$. Pair terms indexed by $j,N-j$. Following the initial $-w_1-w_2$, the full blocks are $2w_{3l}-w_{3l+1}-w_{3l+2}\ge0$. For $m=2k$ the final unpaired term is $w_{3k}$; for $m=2k+1$ the final partial block is $2w_{3k}-w_{3k+1}\ge0$. Hence $\lambda\ge -w_1-w_2$, and the derivative is at most $-w_1+4w_2<0$ because $w_2/w_1=1/(8\cos^3(\pi/N))\le 1/(3\sqrt3)$. The energies agree at $\varepsilon=0$, so the relabeled configuration has lower energy for all sufficiently small positive $h$.

For a finite example, set $m=2$ and $h=0.12$. At azimuths $0,\pi/3,\ldots,5\pi/3$, assign heights $(-h,+h,-h,+h,0,0)$, respectively. This keeps two charges on each original latitude but loses regular spacing on each ring.

For the exact rigid lower bound, (2) reduces the minimization to a convex function $f(x)$, which here includes the fixed within-ring energy. At $x_0=0.514715502139$, the tangent bound gives $f(x)\ge f(x_0)-|f'(x_0)|$ for all $x\in[0,1]$. The interval calculation in Appendix A certifies that every rigid configuration has energy above $10.91438$, whereas the six-angle configuration has energy below $10.90715$. The certified margin is greater than $0.00724$.

If the latitudes themselves can vary, even stationarity may fail. For $m=2$ in the aligned regime the total energy is $E(h)=4\sqrt2+3/2+1/h+1/\sqrt{1-h^2}$. At $h=3/5$, $E'(h)=75/64-25/9<0$. The rigid optimum at this height is therefore not even stationary against symmetric changes in latitude.

## References

1. M. Bilogliadov, *Equilibria of the field generated by point charges*, [arXiv:1404.7198](https://arxiv.org/abs/1404.7198), 2014.
2. D. L. Ferrario and A. Portaluri, *On the dihedral n-body problem*, Nonlinearity 21 (2008). [DOI](https://doi.org/10.1088/0951-7715/21/6/009).
3. X. Yu and S. Zhang, *Twisted angles for central configurations formed by two twisted regular polygons*, [arXiv:1110.3375](https://arxiv.org/abs/1110.3375), 2011.
4. G. Khimshiashvili, G. Panina and D. Siersma, *Equilibria of three constrained point charges*, J. Geom. Phys. 106 (2016), 42–50. [DOI](https://doi.org/10.1016/j.geomphys.2016.03.006).

**Disclosure.** GPT-6.2 Astra and Sol were used to develop and check the proof, search the literature, and write and test the interval calculations. Claude Fable 5.2 (Medium) reviewed an earlier version. The current draft has not completed a Fable 5.2 High review. AI was also used in writing and editing this manuscript. Priority has not been established, and the draft has not been reviewed by a human expert.

## Appendix A. Interval calculations

### A.1. Signs of the limiting curvature

The following script uses mpmath interval arithmetic to evaluate the partial sums and apply the analytic tail bound of Section 6. The second script verifies the same signs using only rational and outward-rounded integer arithmetic. It obtains $\pi$ from Machin’s formula and alternating series bounds.

~~~python
from mpmath import iv

iv.dps = 45
N, pi = 5000, iv.pi

def kernel(q, d):
    v = q*q + d*d
    return (2*q*q - d*d) / (v*v*iv.sqrt(v))

def partial(decimal):
    c = iv.mpf(decimal)
    total = -1/(4*c**3)
    for k in range(1, N + 1):
        total += 2*kernel((2*k-1)*pi, c) + 4*kernel(2*k*pi, 2*c)
    return total

tail = 6/(pi**3*N*N)
assert (partial("1.3114185").b + tail).b < 0
assert (partial("1.3114187").a - tail).a > 0
~~~

~~~python
"""Exact integer interval certificate for the Thomson 3-ring lattice bracket.

Endpoints are scaled by Q; arithmetic uses outward integer floor/ceiling
(including negative intervals). Neither mpmath nor binary floats are used.
"""

from dataclasses import dataclass
from fractions import Fraction
from math import isqrt

Q = 10**45
N = 5000

def ceildiv(p, q):
    assert q > 0
    return -((-p) // q)

@dataclass(frozen=True)
class I:
    lo: int
    hi: int

    @staticmethod
    def point(value):
        x = Fraction(value) * Q
        return I(x.numerator // x.denominator, ceildiv(x.numerator, x.denominator))

    def __add__(self, other):
        return I(self.lo + other.lo, self.hi + other.hi)

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        products = [a*b for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return I(min(products) // Q, ceildiv(max(products), Q))

    def __truediv__(self, other):
        assert other.lo > 0
        corners = [(a*Q,b) for a in (self.lo,self.hi) for b in (other.lo,other.hi)]
        return I(min(a // b for a,b in corners), max(ceildiv(a,b) for a,b in corners))

    def sqrt(self):
        assert self.lo >= 0
        floor = isqrt(self.lo * Q)
        m = self.hi * Q
        g = isqrt(m)
        return I(floor, g + (g*g < m))

def atan_reciprocal(q, n):
    # The alternating series remainder lies between zero and its first term.
    s = sum((Fraction((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(n)), Fraction(0))
    t = s + Fraction((-1)**n, (2*n+1)*q**(2*n+1))
    return I(I.point(min(s,t)).lo, I.point(max(s,t)).hi)

pi = I.point(16)*atan_reciprocal(5,40)-I.point(4)*atan_reciprocal(239,15)
assert pi.lo > 3 * Q
ONE, TWO, FOUR = map(I.point, (1,2,4))

def K(q,d):
    q2, d2 = q*q, d*d
    v = q2+d2
    return (TWO*q2-d2)/(v*v*v.sqrt())

def get_enclosure(c_decimal):
    c = I.point(c_decimal)
    result = -(ONE/(FOUR*c*c*c))
    for k in range(1,N+1):
        result += TWO*K(I.point(2*k-1)*pi, c) + FOUR*K(I.point(2*k)*pi, TWO*c)
    # For q!=0, |K(q,d)| <= 2/|q|^3. Paired omitted terms have absolute sum
    # at most (12/pi^3)*sum_{k>N} k^-3 <= 6/(pi^3*N^2) < 2/(9*N^2).
    error = I.point(Fraction(2,9*N*N)).hi
    return result, I(result.lo-error, result.hi+error)

if __name__ == '__main__':
    for c, desired in [('1.3114185',-1), ('1.3114187',1)]:
        partial, total = get_enclosure(c)
        assert (total.hi < 0 if desired < 0 else total.lo > 0)
        print(c, 'signed enclosure, endpoints integers over', Q)
        print(' partial:',partial)
        print(' total:  ',total)
~~~

### A.2. A finite competitor at the same latitudes

For $m=2$, the within-ring term is $1/2+1/r$, where $r=\sqrt{1-h^2}$. With $C_{A,B}(t)=2((A-Bt)^{-1/2}+(A+Bt)^{-1/2})$, the total rigid energy at reduced coordinate $x$ is
$$
f(x)=\frac12+\frac1r+
2C_{2,2r}\!\left(\sqrt{\frac{1-x}{2}}\right)
+C_{2+2h^2,2r^2}(x).
$$
The code evaluates a lower bound from the tangent to $f$ and calculates the six-point competitor directly.

~~~python
from itertools import combinations
from mpmath import iv

iv.dps = 45
h, x = iv.mpf("0.12"), iv.mpf("0.514715502139")
half = iv.mpf("0.5")
r, p = iv.sqrt(1 - h*h), iv.sqrt((1 - x)/2)
A, B, C, D = 2, 2*r, 2+2*h*h, 2*r*r

def cross(a, b, t):
    return 2*(1/iv.sqrt(a-b*t) + 1/iv.sqrt(a+b*t))

def slope(a, b, t):
    return b*((a-b*t)**(-3*half) - (a+b*t)**(-3*half))

# f is the exact rigid energy as a function of x in [0,1].
f = half + 1/r + 2*cross(A,B,p) + cross(C,D,x)
df = slope(C,D,x) - slope(A,B,p)/(2*p)
# Convexity gives f(y) >= f(x)+f'(x)*(y-x) >= f(x)-|f'(x)|.
lower = f - abs(df)

# Angles are j*pi/3, with ring membership [-h,+h,-h,+h,0,0].
z = [-h,h,-h,h,iv.mpf(0),iv.mpf(0)]
radii = [r,r,r,r,iv.mpf(1),iv.mpf(1)]
cos_lookup = [iv.mpf(1),half,-half,iv.mpf(-1),-half,half]
alt = sum(
    1/iv.sqrt((z[i]-z[j])**2 + (radii[i]-radii[j])**2
              + 2*radii[i]*radii[j]*(1-cos_lookup[j-i]))
    for i,j in combinations(range(6),2)
)
assert lower.a > iv.mpf("10.91438")
assert alt.b < iv.mpf("10.90715")
assert (lower-alt).a > iv.mpf("0.00724")
print("lower bound",lower,"alternative",alt,"gap",lower-alt)
~~~
