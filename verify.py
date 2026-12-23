"""Integer interval certificate for the scalar inequality in paper.md."""
from fractions import Fraction
from math import isqrt

S = 10**9
PI_LO = 3141592653  # in units 1/S
GRID = 2048
DEN = 2**20
CUTOFF = 81


def check_pi():
    # Machin's identity, alternating lower and upper sums.
    def series(n, terms):
        return sum(Fraction((-1)**i, (2*i+1)*n**(2*i+1))
                   for i in range(terms))
    assert 16*series(5, 10) - 4*series(239, 5) > Fraction(PI_LO, S)


def ceil_ratio(u, v):
    return -((-u) // v)


def atan_pi(p, q):
    # Upper bound in units 1/S for arctan(p/q)/pi, p>=0, q>0.
    num = p*(15*q*q + 4*p*p)
    den = q*(15*q*q + 9*p*p)
    return ceil_ratio(num*S*S, den*PI_LO)


def root(num, den):
    # Floor of S*sqrt(num/den), exactly.
    return isqrt((num*S*S)//den)


def inner(u_lo, u_hi):
    # One upper bound for h(x), x<=1, with u=sqrt(1-x*x).
    # u_lo and u_hi are enclosures in units 1/S.
    return max(S//8, atan_pi(2*u_hi, 3*S),
               ceil_ratio(3*(50*S-173*u_lo), 8*50))


def outer(v_lo):
    # Upper bound on h(x) for x>=1, v=sqrt(x*x-1).
    # v_lo is a lower bound in units 1/S.
    y = isqrt(2*v_lo*S//3)
    if y >= S:
        return 0
    return min(3*S//8, 2*atan_pi(S-y, S+y))


def check_integral():
    total = 0
    for j in range(GRID):
        u_lo = root(GRID**2-(j+1)**2, GRID**2)
        u_hi = root(GRID**2-j*j, GRID**2) + 1
        total += inner(u_lo, u_hi)
        v_lo = root((GRID+j)**2-GRID**2, GRID**2)
        total += outer(v_lo)
    assert total*125 < 29*GRID*S
    print("Integral upper sum (numerator, denominator):", total, GRID*S)
    # 1/2 - (6/25)/sqrt(81) > 2*(29/125 + 1/(4*81)).
    assert Fraction(1, 2)-Fraction(6, 25*9) > 2*(Fraction(29, 125)+Fraction(1, 324))


def margin(n, lo, hi):
    # n <= lo/DEN <= b <= hi/DEN <= n+1.
    left = PI_LO*lo*lo//(4*DEN**2)
    right = 0
    for j in range(1, n+1):
        m = (j*DEN)**2
        left -= root(hi*hi-m, DEN**2) + 1
        u_lo = root(lo*lo-m, lo*lo)
        u_hi = root(hi*hi-m, hi*hi) + 1
        right += inner(u_lo, u_hi)
    for j in range(n+1, 2*(n+1)+1):
        right += outer(root((j*DEN)**2-hi*hi, hi*hi))
    return left - 2*right


def check_intervals():
    count = 0
    minimum = S
    width = DEN
    for n in range(1, CUTOFF):
        stack = [(n*DEN, (n+1)*DEN)]
        while stack:
            lo, hi = stack.pop()
            gap = margin(n, lo, hi)
            if gap > 0:
                count += 1
                minimum = min(gap, minimum)
                width = min(width, hi-lo)
            else:
                mid = (lo+hi)//2
                assert lo < mid < hi, (n, lo, hi, gap)
                stack.extend([(lo, mid), (mid, hi)])
    print("Certified closed subintervals of [1, 81]:", count)
    print("Smallest accepted width:", Fraction(width, DEN))
    print("Smallest certified margin in billionths:", minimum)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    check_pi()
    check_integral()
    check_intervals()
    print("PASS: strict scalar inequality for every real b >= 1")
