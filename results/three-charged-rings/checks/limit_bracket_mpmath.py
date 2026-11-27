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
