"""Strictly enclose the critical gamma threshold. Integer arithmetic only."""
D = 200
U = 10**25
K = 1000
N = 400

def log_lower(a, b):
    # All logs used here have arguments >= 1.
    if a < b or b <= 0:
        raise ValueError((a,b))
    z = (a-b)*U//(a+b)
    y = z
    s = 0
    for j in range(25):
        s += 2*y//(2*j+1)
        y = y*z*z//(U*U)
    return s

log2 = log_lower(2,1)

def margin(p, x):
    # p and x are in units of 1/D.  Lower bound on psi(p+2)-log(x).
    a = p+K*D-D//2
    b = x
    d = 0
    while 2*b <= a:
        b *= 2
        d += log2
    d += log_lower(a,b)
    for j in range(2,K):
        t = p+j*D
        d -= (U*D+t-1)//t
    lo = hi = U
    total = 0
    for k in range(1,N+1):
        t = p+k*D
        lo = lo*x//t
        hi = (hi*x+t-1)//t
        coef = k*d-U
        total += coef*(lo if coef >= 0 else hi)
        d += U*D//(t+D)
    return total-U*U//2

def main():
    left = count = 0
    gap = U*U
    while left < 100*D:
        right = left+(2 if left < D else 10)
        val = margin(right,left+125)
        if val <= 0:
            raise ArithmeticError((left,right,val))
        gap = min(gap,val)
        count += 1
        left = right
    print("critical threshold:",count,"intervals, minimum lower margin in units of 1e-50",gap)

if __name__ == "__main__":
    main()
