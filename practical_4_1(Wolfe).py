# Practical 4.1 : Wolfe's method
# Max Z = 4x1 + 6x2 - 2x1^2 - 2x1x2 - 2x2^2  s.t.  x1 + 2x2 <= 2, x1, x2 >= 0
from fractions import Fraction as F

names = ['x1', 'x2', 'lam1', 'mu1', 'mu2', 'v1', 'v2', 's1']
# Modified LP from the Kuhn-Tucker conditions (last column = RHS)
T = [[F(v) for v in r] for r in [[4, 2, 1, -1, 0, 1, 0, 0, 4],    # 4x1+2x2+lam1-mu1+v1 = 4
                                 [2, 4, 2, 0, -1, 0, 1, 0, 6],    # 2x1+4x2+2lam1-mu2+v2 = 6
                                 [1, 2, 0, 0, 0, 0, 0, 1, 2]]]    # x1+2x2+s1 = 2
c = [F(v) for v in [0, 0, 0, 0, 0, -1, -1, 0]]                    # Max Zv = -v1 - v2
partner = {0: 3, 3: 0, 1: 4, 4: 1, 2: 7, 7: 2}                   # complementary pairs
basis = [5, 6, 7]

def delta():
    return [sum(c[basis[r]] * T[r][j] for r in range(3)) - c[j] for j in range(8)]

def show(title):
    zv = sum(c[basis[r]] * T[r][8] for r in range(3))
    print(f"\n{title}\n{'Basis':>5}{'XB':>6}" + "".join(f"{n:>6}" for n in names))
    for r in range(3):
        print(f"{names[basis[r]]:>5}{str(T[r][8]):>6}" + "".join(f"{str(v):>6}" for v in T[r][:8]))
    print(f"{'Zv=' + str(zv):>11}" + "".join(f"{str(d):>6}" for d in delta()))

show("Starting table")
k = 0
while True:
    d = delta()
    ok = [j for j in range(8) if d[j] < 0 and partner.get(j) not in basis]   # restricted entry
    if not ok:
        break
    e = min(ok, key=lambda j: (d[j], j))
    r = min((T[i][8] / T[i][e], i) for i in range(3) if T[i][e] > 0)[1]
    out = names[basis[r]]
    T[r] = [v / T[r][e] for v in T[r]]
    for i in range(3):
        if i != r:
            T[i] = [a - T[i][e] * b for a, b in zip(T[i], T[r])]
    basis[r] = e
    k += 1
    show(f"Iteration {k}: {names[e]} enters, {out} leaves")

sol = {names[j]: T[r][8] for r, j in enumerate(basis)}
x1, x2 = sol.get('x1', F(0)), sol.get('x2', F(0))
Z = 4*x1 + 6*x2 - 2*x1**2 - 2*x1*x2 - 2*x2**2
print("\nBasic solution:", {n: str(v) for n, v in sol.items()})
print(f"x1 = {x1}, x2 = {x2}, Max Z = {Z} = {float(Z):.4f}")
