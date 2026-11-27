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
