"""Original exact-arithmetic checks; no upstream implementation imported."""
from fractions import Fraction
from math import gcd, isqrt
import itertools
import sys

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

def ceil_sqrt(n):
    r = isqrt(n)
    return r + (r*r < n)

def stride(start, L):
    while gcd(start,L) != 1:
        start += 1
    return start

def rot(k, M):
    """Exact normalized coordinates, following the manuscript eq:rot."""
    L = max(2, ceil_sqrt((M+8)//9))
    r,q = k%9,k//9
    pr,pc = stride(5,L),stride(7,L)
    x = Fraction(2,3)*(r%3-1+Fraction((q//L*pc+3*r)%L,L-1)-Fraction(1,2))
    y = Fraction(2,3)*(r//3-1+Fraction((q*pr)%L,L-1)-Fraction(1,2))
    return x,y

def determinant3(a):
    return sum(a[0][j]*(a[1][(j+1)%3]*a[2][(j+2)%3]-a[1][(j+2)%3]*a[2][(j+1)%3]) for j in range(3))

def check():
    count = 0
    for L in range(1,101):
        for p in range(1,101):
            if gcd(p,L)==1:
                require(len({k*p%L for k in range(L)})==L,"stride permutation")
                count += 1
    first = None
    for M in range(1,257):
        seen = {}
        for k in range(M):
            c = rot(k,M)
            if c in seen and first is None:
                first=(M,seen[c],k,c)
            seen[c]=k
    require(first is not None,"expected shared endpoint collision")
    # A centered Cartesian affine matrix has vanishing 3x3 minors.
    xs=[-2,0,2]; ys=[-3,1,2]
    a=[[2*x+3*y for x in xs] for y in ys]
    require(determinant3(a)==0,"Cartesian minor")
    # Non-Cartesian layout: affine function x gives identity minus mean.
    b=[[Fraction(int(i==j))-Fraction(1,4) for j in range(4)] for i in range(4)]
    minor=determinant3([r[:3] for r in b[:3]])
    require(minor==Fraction(1,4),"non-Cartesian rank witness")
    # At s=1/n², |s|^(3/2)/s²=n exactly.
    for n in range(1,101):
        s=Fraction(1,n*n)
        require(Fraction(1,n**3)/(s*s)==n,"Taylor ratio")
    print("Coprime stride cases:",count)
    print("First shared-coordinate collision for 1<=M<=256:",first)
    print("Non-Cartesian centered affine 3x3 minor:",minor)
    print("Taylor ratios checked: 100")
    print("EXACT CHECKS PASSED (finite evidence only)")

if __name__=="__main__":
    check()
