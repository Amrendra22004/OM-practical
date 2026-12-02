# Practical 3.3 : EOQ with back-ordering
from math import sqrt

D, Co, P = 10000, 10, 20
Ch, Cs = 0.20 * P, 0.25 * P          # Rs 4 and Rs 5 per unit per year

Q = sqrt(2 * D * Co / Ch * (Ch + Cs) / Cs)
S = Q * Ch / (Ch + Cs)
print(f"(a) Optimum lot size Q* = {Q:.2f}")
print(f"(b) Back-order quantity S* = {S:.2f}")
print(f"(c) Maximum inventory = {Q - S:.2f}")

TC_back = sqrt(2 * D * Co * Ch * Cs / (Ch + Cs))
TC_no = sqrt(2 * D * Co * Ch)
print(f"(d) EOQ without back-order = {sqrt(2*D*Co/Ch):.2f}")
print(f"    Cost without back-order = Rs {TC_no:.2f}")
print(f"    Cost with back-order    = Rs {TC_back:.2f}")
print(f"    Annual saving = Rs {TC_no - TC_back:.2f}")
