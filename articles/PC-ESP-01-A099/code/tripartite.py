"""Optional numerical stress test. Use NumPy 2.3.5. This does not certify universal statements."""
import numpy as np

rng = np.random.default_rng(312099)
def pos(x):
    return np.maximum(np.linalg.eigvalsh(x), 0).sum()

def check(condition):
    if not condition:
        raise ArithmeticError("Counterexample or numerical error")

def lift(a, sites, d):
    rem = [i for i in range(3) if i not in sites]
    order = list(sites) + rem
    inv = list(np.argsort(order))
    x = np.kron(a, np.eye(d**len(rem))).reshape([d]*6)
    return x.transpose(inv+[j+3 for j in inv]).reshape(d**3,d**3)

def run(state):
    d = len(state)
    state = state / np.linalg.norm(state)
    v = state.ravel()
    r = np.outer(v, v.conj())
    I = np.eye(d**3)
    M = np.zeros_like(I, dtype=complex)
    S = np.zeros_like(M)
    L, D = 3., 3.
    top, largest = [], []
    for i in range(3):
        jk = tuple(j for j in range(3) if j != i)
        a = np.moveaxis(state,i,0).reshape(d,-1)
        x = a @ a.conj().T
        y = a.T @ a.conj()
        S += lift(x, (i,), d)
        M += lift(y, jk, d)
        vals, vecs = np.linalg.eigh(x)
        L -= vals @ vals
        D -= vals[-1]
        largest.append(vals[-1])
        top.append(vecs[:,-1])
    tol = 1.e-8
    vacuum = np.kron(np.kron(top[0], top[1]), top[2])
    val = pos(M-I)
    check(val <= 2+4*L/3+tol)
    check(val <= 2+D*(5/3-np.sqrt(abs(D))/(2+np.sqrt(abs(D))))+tol)
    f = max(abs(np.vdot(vacuum, v))**2, abs(v[0])**2)
    if d == 2 or f >= 41/50 or max(largest) <= 1/np.sqrt(2):
        check(val <= 2+tol)
    if d == 2:
        eig = np.linalg.eigvalsh(M)[::-1]
        check(np.all(eig[:3] <= np.array([3-D, 1+min(D, .5), 1])+tol))
    for b in (-1/d, 0.25, 1., 1.75):
        y = S+b*M+b*b*r
        levels = [3+3*b+b*b, 2+b, 1, 0]
        weights = [1,3*(d-1),3*(d-1)**2,(d-1)**3]
        reference = np.repeat(levels,weights)
        vals, vecs = np.linalg.eigh(y)
        check(np.all(np.cumsum(vals[::-1]) <= np.cumsum(reference)+tol))
        if b == 1.75:
            basis = vecs[:,vals>2+b]
            Q = basis @ basis.conj().T
            W2 = (2*I+r-S)/4-(I-S+M-r)/8
            u = np.vdot(v,Q@v).real
            check(L <= 8*np.vdot(Q,W2).real+4*(1-u)+tol)
    return 1

count = 0
for d in (2,3,4,5):
    shape = (d,)*3
    eye = np.eye(d)
    ghz = np.einsum("xi,xj,xk->ijk",eye,eye,eye)
    count += run(ghz)
    for i in range(3):
        count += run(np.moveaxis(np.einsum("i,jk->ijk",eye[0],eye),0,i))
    for t in range(32):
        state = rng.normal(size=shape)+1j*rng.normal(size=shape)
        state[0,0,0] = 0
        state /= np.linalg.norm(state)
        for delta in (0, 1e-6, .18, .41, 1):
            z = state * np.sqrt(delta)
            z[0,0,0] = np.sqrt(1-delta)
            count += run(z)
print(count, "states, four spectral comparisons per state. Tolerance 1e-8.")
