# Practical 1.1 : Travel package planning (Graphical method)
import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial import HalfspaceIntersection, ConvexHull

# --- 1. Original Question Values ---
N = 200
fixed_cost = 200000
prices = np.array([10000, 7000, 6500])
hotel = np.array([3000, 2200, 1900])
meals = np.array([4750, 2500, 2200])
pct_d_min, max_d = 0.10, 60
pct_s_min, pct_s_max = 0.35, 0.70
pct_e_min = 0.30
min_ds = 120

# --- 2. Restated 2-Variable LPP Parameters (using x3 = N - x1 - x2) ---
c1, c2, c3 = prices - hotel - meals
d_min, d_max = N * pct_d_min, max_d
s_min, s_max = N * pct_s_min, N * pct_s_max
max_ds = N - (N * pct_e_min)          # x3 >= 60 => x1 + x2 <= 140

# Restated Objective: Z = base_profit + (c1 - c3)x1 + (c2 - c3)x2
base_profit = c3 * N - fixed_cost
coeff_x1, coeff_x2 = c1 - c3, c2 - c3
print(f"Restated Objective: Maximize Z = {base_profit} {coeff_x1:+}x1 {coeff_x2:+}x2\n")

# --- 3. Graphical Method: Corner Points & Evaluation ---
# Inequalities in the form A*x1 + B*x2 + C <= 0
halfspaces = np.array([
    [-1, 0, d_min],        # x1 >= d_min
    [1, 0, -d_max],        # x1 <= d_max
    [0, -1, s_min],        # x2 >= s_min
    [0, 1, -s_max],        # x2 <= s_max
    [-1, -1, min_ds],      # x1 + x2 >= min_ds
    [1, 1, -max_ds]        # x1 + x2 <= max_ds
])
interior_pt = np.array([(d_min + d_max) / 2,
                        (min_ds - d_min + max_ds - d_max) / 2])
hs = HalfspaceIntersection(halfspaces, interior_pt)
pts = np.round(hs.intersections[ConvexHull(hs.intersections).vertices], 2)
profits = [base_profit + coeff_x1 * x1 + coeff_x2 * x2 for x1, x2 in pts]
opt_idx = np.argmax(profits)
opt_x1, opt_x2 = pts[opt_idx]
opt_x3 = N - opt_x1 - opt_x2

for (x1, x2), p in zip(pts, profits):
    print(f"Vertex ({x1:g}, {x2:g}) -> Economy={N - x1 - x2:g} | Profit = Rs. {p:,.0f}")
print(f"\nOptimal Solution: Deluxe={opt_x1:g}, Standard={opt_x2:g}, Economy={opt_x3:g}")
print(f"Maximum Profit: Rs. {profits[opt_idx]:,.0f}")

# --- 4. Plotting the Feasible Region ---
x_vals = np.linspace(d_min * 0.75, d_max * 1.1, 200)
plt.axvline(d_min, color="g", ls="--", label=f"x1 >= {d_min:g}")
plt.axvline(d_max, color="g", ls=":", label=f"x1 <= {d_max:g}")
plt.axhline(s_min, color="b", ls="--", label=f"x2 >= {s_min:g}")
plt.axhline(s_max, color="b", ls=":", label=f"x2 <= {s_max:g}")
plt.plot(x_vals, min_ds - x_vals, "r-", label=f"x1 + x2 >= {min_ds:g}")
plt.plot(x_vals, max_ds - x_vals, "m-", label=f"x1 + x2 <= {max_ds:g}")
plt.fill(pts[:, 0], pts[:, 1], alpha=0.3, color="gray", label="Feasible Region")
plt.plot(pts[:, 0], pts[:, 1], "ko", ms=5, label="Corner Points")
plt.plot(opt_x1, opt_x2, "ro", ms=9, label=f"Optimal ({opt_x1:g}, {opt_x2:g})")
plt.xlim(x_vals[0], x_vals[-1])
plt.ylim(s_min * 0.85, s_max * 1.05)
plt.xlabel("x1 (Deluxe Packages)")
plt.ylabel("x2 (Standard Packages)")
plt.title("Graphical Method: 2D Restated LPP")
plt.legend(bbox_to_anchor=(1.05, 1), loc="upper left")
plt.grid(True, ls=":", alpha=0.6)
plt.tight_layout()
plt.show()
