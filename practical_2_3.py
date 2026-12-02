# Practical 2.3 : Max Z = x1 + 4x2  s.t. 2x1 + 4x2 <= 7, 5x1 + 3x2 <= 15
from fractions import Fraction as F
from math import floor
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

names = ["x1", "x2", "s1", "s2"]
T = [[F(2), F(4), F(1), F(0), F(7)],       # rows: coefficients | RHS
     [F(5), F(3), F(0), F(1), F(15)]]
z = [F(-1), F(-4), F(0), F(0), F(0)]       # Zj - Cj row | Z
basis = [2, 3]

def show(title):
    print("\n" + title)
    print("Basis " + " ".join(f"{n:>5}" for n in names) + "   RHS")
    for b, row in zip(basis, T):
        print(f"{names[b]:>5} " + " ".join(f"{str(v):>5}" for v in row))
    print(f"{'Zj-Cj':>5} " + " ".join(f"{str(v):>5}" for v in z))

def pivot(r, c):
    global z
    T[r] = [v / T[r][c] for v in T[r]]
    for k in range(len(T)):
        if k != r:
            T[k] = [a - T[k][c] * b for a, b in zip(T[k], T[r])]
    z = [a - z[c] * b for a, b in zip(z, T[r])]
    basis[r] = c

def simplex():                              # primal simplex (maximisation)
    while min(z[:-1]) < 0:
        c = z.index(min(z[:-1]))
        r = min((T[i][-1] / T[i][c], i) for i in range(len(T)) if T[i][c] > 0)[1]
        pivot(r, c)

def dual_simplex():                         # restores feasibility after a cut
    while min(row[-1] for row in T) < 0:
        r = min(range(len(T)), key=lambda i: T[i][-1])
        c = min((z[j] / -T[r][j], j) for j in range(len(names)) if T[r][j] < 0)[1]
        pivot(r, c)

def values():
    return {names[b]: T[r][-1] for r, b in enumerate(basis)}

show("Initial tableau")
simplex()
show("Optimal LP tableau")
v = values()
print("LP optimum: x1 =", v.get("x1", 0), " x2 =", v["x2"], " Z =", z[-1])

# Gomory fractional cuts
cuts = 0
while any(T[r][-1].denominator != 1 for r in range(len(T))):
    r = max(range(len(T)), key=lambda i: T[i][-1] - floor(T[i][-1]))
    f = [a - floor(a) for a in T[r]]        # fractional parts of the chosen row
    k = len(names)
    for row in T: row.insert(k, F(0))
    z.insert(k, F(0))
    cuts += 1
    names.append(f"g{cuts}")
    T.append([-a for a in f[:-1]] + [F(1), -f[-1]])
    basis.append(k)
    dual_simplex()
    show(f"After Gomory cut {cuts}")

v = values()
print("\nInteger optimum: x1 =", v.get("x1", 0), " x2 =", v["x2"], " Z = Rs.", z[-1])

# SciPy cross-check
A, b = [[2, 4], [5, 3]], [7, 15]
ip = milp([-1, -4], constraints=LinearConstraint(A, ub=b), integrality=[1, 1],
          bounds=Bounds(0, np.inf))
print("SciPy MILP:", ip.x, " Z =", -ip.fun)
