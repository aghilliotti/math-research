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
