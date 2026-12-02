# Practical 1.3 : Investment strategy (Transportation problem)
import numpy as np
import pandas as pd

# --- 1. Original Question Parameters ---
returns = np.array([
    [0.80, 0.90, 0.60, 0.75, 1.00],   # Year 1
    [0.55, 0.65, 0.40, 0.60, 0.50],   # Year 2
    [0.30, 0.25, 0.30, 0.50, 0.20],   # Year 3
    [0.15, 0.12, 0.25, 0.35, 0.10]])  # Year 4
supply = np.array([500, 600, 750, 800], dtype=float)
demand = np.array([750, 600, 500, 800, 1000], dtype=float)

# --- 2. Balance Problem (Add Dummy Source Row) ---
s = np.append(supply, demand.sum() - supply.sum())
d = demand.copy()
C = np.vstack((returns, np.zeros(len(demand))))

# --- 3. Transportation Allocation (Matrix Maximum Method) ---
alloc = np.zeros_like(C)
C_work = C.copy()
# Allocate to the cell with the highest return first
while s.sum() > 0:
    i, j = np.unravel_index(np.argmax(C_work), C_work.shape)
    qty = min(s[i], d[j])
    alloc[i, j] = qty
    s[i] -= qty
    d[j] -= qty
    if s[i] == 0: C_work[i, :] = -1
    if d[j] == 0: C_work[:, j] = -1

# --- 4. Display Optimal Transportation Table ---
cols = ["Type A", "Type B", "Type C", "Type D", "Type E"]
rows = ["Year 1", "Year 2", "Year 3", "Year 4", "Dummy (Unused)"]

df = pd.DataFrame(alloc, index=rows, columns=cols)
df["Available (Supply)"] = np.append(supply, demand.sum() - supply.sum())
df.loc["Max Limit (Demand)"] = np.append(demand, demand.sum())
print("--- Optimal Transportation Table (in Rs. 000's) ---")
print(df, "\n")

total_return = np.sum(alloc * C)
print(f"Maximum Net Return: Rs. {total_return:,.2f} (in 000's) = Rs. {total_return * 1000:,.2f}")
