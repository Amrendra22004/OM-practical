# Practical 3.4 : Quantity discount
from math import sqrt

D, Co, P, i = 8 * 200, 500, 400, 0.40
Pd = P * 0.90                        # discounted price

def cost(Q, price):
    return D * price, D / Q * Co, Q / 2 * i * price

print(f"Annual demand = {D}, EOQ at Rs 400 = {sqrt(2*D*Co/(i*P)):.2f}, "
      f"EOQ at Rs 360 = {sqrt(2*D*Co/(i*Pd)):.2f} (< 500)")
print(f"{'Policy':<24}{'Purchase':>10}{'Ordering':>10}{'Carrying':>10}{'Total':>10}")
tot = {}
for name, Q, pr in [("Last year (Q=200)", 200, P), ("Pure EOQ (Q=100)", 100, P),
                    ("Manager (Q=500)", 500, Pd)]:
    c = cost(Q, pr)
    tot[name] = sum(c)
    print(f"{name:<24}" + "".join(f"{v:>10,.0f}" for v in c) + f"{sum(c):>10,.0f}")
s = tot["Last year (Q=200)"] - tot["Manager (Q=500)"]
print(f"Saving vs last year = Rs {s:,.0f} ({s / tot['Last year (Q=200)'] * 100:.2f} %)")
