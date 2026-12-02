# Practical 4.2 : Minimise z = x1^2 + x2^2 s.t. x1 + x2 >= 4, 2x1 + x2 >= 5, x1, x2 >= 0
import sympy as sp
from itertools import product

x1, x2, l1, l2 = sp.symbols('x1 x2 lam1 lam2', real=True)
z = x1**2 + x2**2
g1, g2 = 4 - x1 - x2, 5 - 2*x1 - x2            # constraints as g <= 0
L = z + l1*g1 + l2*g2
stat = [sp.diff(L, x1), sp.diff(L, x2)]
print("Stationarity:", stat[0], "= 0 ;", stat[1], "= 0")

for a1, a2 in product([True, False], repeat=2):  # active / inactive combinations
    eqs = stat + [g1 if a1 else l1, g2 if a2 else l2]
    s = sp.solve(eqs, [x1, x2, l1, l2], dict=True)[0]
    ok = (g1.subs(s) <= 0 and g2.subs(s) <= 0 and s[l1] >= 0 and s[l2] >= 0
          and s[x1] >= 0 and s[x2] >= 0)
    print(f"g1 {'active  ' if a1 else 'inactive'}, g2 {'active  ' if a2 else 'inactive'}: "
          f"x1={s[x1]}, x2={s[x2]}, lam1={s[l1]}, lam2={s[l2]} -> {'KT satisfied' if ok else 'rejected'}")
    if ok:
        best = s
print(f"Optimum: x1 = {best[x1]}, x2 = {best[x2]}, min z = {z.subs(best)}")
