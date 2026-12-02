# Practical 2.1 : Two-person zero-sum game
import numpy as np
from scipy.optimize import linprog

# Payoff to A (+ve : A receives, -ve : A pays); rows A1-A3, columns B1-B2
P = np.array([[-1, 6], [2, 4], [-2, -6]], dtype=float)
m, n = P.shape

row_min, col_max = P.min(axis=1), P.max(axis=0)
print("Row minima :", row_min, " Column maxima :", col_max)
print("Maximin =", row_min.max(), "-> A plays A%d" % (row_min.argmax() + 1))
print("Minimax =", col_max.min(), "-> B plays B%d" % (col_max.argmin() + 1))
if row_min.max() == col_max.min():
    print("Saddle point at (A%d, B%d), value V = %.0f"
          % (row_min.argmax() + 1, col_max.argmin() + 1, row_min.max()))

# LP check for player A: maximise v s.t. sum_i x_i P_ij >= v, sum x_i = 1
res = linprog(np.r_[np.zeros(m), -1], A_ub=np.c_[-P.T, np.ones(n)],
              b_ub=np.zeros(n), A_eq=[np.r_[np.ones(m), 0]], b_eq=[1],
              bounds=[(0, None)] * m + [(None, None)])
print("LP: A's mixed strategy =", np.round(res.x[:m], 4), " V =", round(res.x[-1], 4))
