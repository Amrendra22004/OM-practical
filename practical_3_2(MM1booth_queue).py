# Practical 3.2 : M/M/1 queue - telephone booth
lam, mu = 1 / 10, 1 / 3              # per minute
rho = lam / mu
print(f"(a) P(person has to wait) = {rho:.4f}")
print(f"(b) Avg. length of non-empty queue = {1 / (1 - rho):.4f}")

# (c) Wq = lam'/(mu(mu - lam')) = 3  ->  lam' = 3 mu^2 / (1 + 3 mu)
lam2 = 3 * mu**2 / (1 + 3 * mu)
print(f"(c) Required lam' = {lam2*60:.2f}/hr (present {lam*60:.2f}/hr)")
print(f"    Increase = {(lam2-lam)*60:.2f}/hr = {(lam2-lam)/lam*100:.2f} %")
print(f"(d) Fraction of day phone is in use = {rho:.4f} ({rho*24:.2f} hours)")
