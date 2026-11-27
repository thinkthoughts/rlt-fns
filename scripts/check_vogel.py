"""Independent geometry probe for the pinned Exp2 Vogel sampling layout.
Uses Python float, not an exact proof or a reproduction of the benchmark.
"""
import math

def det3(a):
    return sum(a[0][j]*(a[1][(j+1)%3]*a[2][(j+2)%3]-a[1][(j+2)%3]*a[2][(j+1)%3]) for j in range(3))

def probe():
    phi = (1+math.sqrt(5))/2
    angle = 2*math.pi/(phi*phi)
    x = [math.sqrt((k+0.5)/256)*math.cos(k*angle) for k in range(256)]
    mean = math.fsum(x)/256
    centered = [v-mean for v in x]
    minor = [[centered[16*i+j] for j in range(3)] for i in range(3)]
    d = det3(minor)
    print("Vogel affine x-field centered leading 3x3 minor:", format(d, ".17g"))
    if abs(d) <= 1e-9:
        raise RuntimeError("numerical nonzero witness not resolved")
    print("VOGEL NUMERICAL PROBE PASSED (not an exact rank proof)")

if __name__ == "__main__":
    probe()
