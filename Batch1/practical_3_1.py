# Practical 3.1 : M/M/1 queue - reservation clerk
lam, mu = 8, 12                      # per hour
def queue(mu):
    return lam**2 / (mu * (mu - lam)), lam / (mu * (mu - lam))   # Lq, Wq (hours)

Lq, Wq = queue(mu)
print(f"Existing : rho = {lam/mu:.4f}, Lq = {Lq:.4f}, Wq = {Wq*60:.2f} min")

mu_new = 60 / 3                      # 3 min per customer
Lq2, Wq2 = queue(mu_new)
print(f"Computer : mu = {mu_new:.0f}/hr, Lq = {Lq2:.4f}, Wq = {Wq2*60:.2f} min")

n, rate = lam * 8, 0.12              # customers per 8-hour day, Rs per minute
old, new = n * Wq * 60 * rate, n * Wq2 * 60 * rate
print(f"Daily waiting cost : existing Rs {old:.2f}, new Rs {new:.2f}")
print(f"Saving per day = Rs {old - new:.2f}")
