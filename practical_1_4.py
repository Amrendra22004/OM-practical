# Practical 1.4 : Typist allocation (Assignment problem)
import numpy as np
import pandas as pd
from itertools import permutations

# --- 1. Original Question Parameters ---
typists = ["A", "B", "C", "D", "E"]
rates = np.array([5, 6, 3, 4, 4])
speeds = np.array([12, 14, 8, 10, 11])
jobs = ["P", "Q", "R", "S", "T"]
pages = np.array([199, 175, 145, 298, 178])

# --- 2. Build Cost Matrix (ceiling function for full billable hours) ---
hours = np.ceil(pages[None, :] / speeds[:, None]).astype(int)
cost = hours * rates[:, None]

# --- 3. Hungarian Row & Column Reduction ---
reduced = cost - cost.min(axis=1, keepdims=True)
reduced = reduced - reduced.min(axis=0, keepdims=True)

print("--- Original Cost Matrix (Rs.) ---")
print(pd.DataFrame(cost, index=typists, columns=jobs), "\n")
print("--- Hungarian Reduced Matrix (After Row & Col Reduction) ---")
print(pd.DataFrame(reduced, index=typists, columns=jobs), "\n")

# --- 4. Find Optimal One-to-One Assignment ---
rows = range(len(typists))
opt_cols = min(permutations(rows), key=lambda cols: cost[rows, cols].sum())

print("--- Optimal Least-Cost Allocation ---")
for r, c in zip(rows, opt_cols):
    print(f"Typist {typists[r]} -> Job {jobs[c]} | {hours[r, c]:2d} hrs @ Rs. {rates[r]}/hr = Rs. {cost[r, c]}")

print(f"\nMinimum Total Cost: Rs. {cost[rows, opt_cols].sum()}")
