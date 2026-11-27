"""Rational interval enclosure of the exact normalized Vogel affine minor."""
from fractions import Fraction as Q
from math import isqrt, factorial

S = 10**24

def point(x):
    if not isinstance(x,(int,Q)):
        raise TypeError('exact rational input required')
    x = Q(x)
    return x, x

def outward(a, b):
    if a > b:
        raise ValueError('reversed interval')
    return Q((a*S).__floor__(), S), Q((b*S).__ceil__(), S)

def add(a,b):
    return outward(a[0]+b[0], a[1]+b[1])

def neg(a):
    return -a[1], -a[0]

def sub(a,b):
    return add(a,neg(b))

def mul(a,b):
    v=[x*y for x in a for y in b]
    return outward(min(v),max(v))

def div(a,b):
    if b[0]<=0<=b[1]:
        raise ValueError('division interval contains zero')
    return mul(a,outward(1/b[1],1/b[0]))

def sqrt(a):
    if a[0]<0:
        raise ValueError('negative sqrt input')
    lo=isqrt((a[0]*S*S).__floor__())
    hi=isqrt((a[1]*S*S).__floor__())+1
    return Q(lo,S),Q(hi,S)

def atan_inv(n):
    # Alternating series at 1/n: 32 terms, next term positive.
    if not isinstance(n,int) or n<2:
        raise ValueError('atan inverse requires integer n >= 2')
    z=Q(1,n)
    v=sum((-1)**j*z**(2*j+1)/ (2*j+1) for j in range(32))
    return outward(v,v+z**65/65)

def pi_interval():
    # Machin identity: pi = 16 atan(1/5) - 4 atan(1/239).
    return sub(mul(point(16),atan_inv(5)),mul(point(4),atan_inv(239)))

def cos_interval(a):
    # Center on a rational midpoint. Taylor degree 47 (odd term zero).
    # Lagrange remainder <= |m|^48/48!; cosine is 1-Lipschitz.
    m=(a[0]+a[1])/2
    rad=(a[1]-a[0])/2
    if abs(m)>4:
        raise ValueError('argument reduction failed')
    v=sum((-1)**j*m**(2*j)/factorial(2*j) for j in range(24))
    err=abs(m)**48/factorial(48)+rad
    return outward(v-err,v+err)

def det3(a):
    d=point(0)
    for j in range(3):
        d=add(d,mul(a[0][j],sub(mul(a[1][(j+1)%3],a[2][(j+2)%3]),mul(a[1][(j+2)%3],a[2][(j+1)%3]))))
    return d

def certificate():
    pi=pi_interval()
    phi=div(add(point(1),sqrt(point(5))),point(2))
    period=mul(point(2),pi)
    angle=div(period,mul(phi,phi))
    xs=[]
    for k in range(256):
        # Any integer reduction is valid by exact periodicity; choose nearest
        # using only rational midpoints, not floating-point trig.
        arg=mul(point(k),angle)
        q=round((arg[0]+arg[1])/(period[0]+period[1]))
        arg=sub(arg,mul(point(q),period))
        xs.append(mul(sqrt(point(Q(2*k+1,512))),cos_interval(arg)))
    total=point(0)
    for x in xs:
        total=add(total,x)
    mean=div(total,point(256))
    minor=[[sub(xs[16*i+j],mean) for j in range(3)] for i in range(3)]
    return det3(minor)

def main():
    lo,hi=certificate()
    # Exact rational comparisons; no float conversion in acceptance decision.
    if not Q(1075694,10**9)<lo<=hi<Q(1075695,10**9):
        raise RuntimeError('positive target enclosure not established')
    print('Vogel determinant lower bound:',lo)
    print('Vogel determinant upper bound:',hi)
    print('VOGEL RATIONAL ENCLOSURE PASSED: 0.001075694 < det < 0.001075695')

if __name__=='__main__':
    main()
