# Practical 1.2 : Boat production planning (Simplex method)
import numpy as np
import pandas as pd
pd.set_option("display.max_columns", None)   # show every column
pd.set_option("display.width", 200)

# --- 1. Original Question Parameters ---
boats = ["Row Boat", "Canoe", "Kayak"]
resources = ["Labor (hrs)", "Wood (board ft)", "Screws (Kg)"]
A = np.array([
    [12, 7, 9],     # Labor
    [22, 18, 16],   # Wood
    [2, 4, 3]       # Screws
], dtype=float)
b = np.array([1260, 19008, 396], dtype=float)
c = np.array([4000, 2000, 5000], dtype=float)

# --- 2. Build Initial Simplex Tableau: [A | I | b] and [-c | 0 | 0] ---
m, n = A.shape
tab = np.vstack([
    np.column_stack([A, np.eye(m), b]),
    np.concatenate([-c, np.zeros(m + 1)])
])
basis = [n + i for i in range(m)]

# --- 3. Simplex Loop ---
while np.any(tab[-1, :-1] < 0):
    col = np.argmin(tab[-1, :-1])                                          # Entering variable
    ratios = np.where(tab[:-1, col] > 0, tab[:-1, -1] / tab[:-1, col], np.inf)
    row = np.argmin(ratios)                                                # Leaving variable
    basis[row] = col
    tab[row] /= tab[row, col]
    for i in range(m + 1):
        if i != row:
            tab[i] -= tab[i, col] * tab[row]

# --- 4. Display Optimal Simplex Tableau (Q2) ---
var_names = ["x1 (Row)", "x2 (Canoe)", "x3 (Kayak)",
             "s1 (Labor)", "s2 (Wood)", "s3 (Screws)"]
row_labels = [var_names[idx] for idx in basis] + ["Z (Revenue)"]
df = pd.DataFrame(np.round(tab, 2), columns=var_names + ["RHS"], index=row_labels)
print("--- Q2: Optimal Simplex Tableau ---")
print(df, "\n")

# --- 5. Extract Solution from Optimal Tableau ---
sol = np.zeros(n + m)
for r_idx, v_idx in enumerate(basis):
    sol[v_idx] = tab[r_idx, -1]
x_opt = sol[:n]        # decision variables (x1, x2, x3)
s_opt = sol[n:]        # slack variables (s1, s2, s3)
max_rev = tab[-1, -1]

print("--- Q3: Optimal Production & Revenue ---")
for name, val in zip(boats, x_opt):
    print(f"{name:10}: {val:g} units")
print(f"Maximum Revenue: Rs. {max_rev:,.2f}\n")

print("--- Q4: Resource Utilization & Spare Capacity ---")
for name, avail, slack in zip(resources, b, s_opt):
    used = avail - slack
    status = (f"Not fully utilized (Spare = {slack:g})" if slack > 0
              else "Fully utilized (Spare = 0)")
    print(f"{name:16}: Used = {used:g} / {avail:g} -> {status}")

print("\n--- Q5: Total Wood Used ---")
wood_used = b[1] - s_opt[1]
print(f"Wood Used: {wood_used:g} board feet")
