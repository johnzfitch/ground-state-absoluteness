"""Remark 2.4, last paragraph: the effective sample size for sessions at unequal steps of time.

For k < 2 and sessions that are at least dt apart, N_eff <= (1 + rho)/(1 - rho) with
rho = exp(-alpha (2 - k) dt).  For N sessions within a time T, N_eff >= w^2 N with
w = exp(-alpha (2 - k) T).  The script tests both on random schedules, and prints the table of the
remark.  It needs only the standard library.

Run:  python3 neff_gaps.py        (the output is in neff_gaps.out)
"""
import math
import random

random.seed(1)


def neff(gaps, c):
    """gaps between successive sessions, counted back from the newest; c = alpha (2 - k)."""
    W, t = [1.0], 0.0
    for g in gaps:
        t += g
        W.append(math.exp(-c * t))
    return sum(W) ** 2 / sum(w * w for w in W)


print("table of Remark 2.4 (alpha dt = 0.1):")
for k in (1.25, 1.5, 1.75, 1.9):
    rho = math.exp(-0.1 * (2 - k))
    print("  k = %-5s rho = %.3f   (1 + rho)/(1 - rho) = %.3f" % (k, rho, (1 + rho) / (1 - rho)))

c, dt = 0.05, 1.0  # k = 1.5, alpha = 0.1 per day, one day
rho = math.exp(-c * dt)
bound = (1 + rho) / (1 - rho)
best = 0.0
for trial in range(20000):
    n = random.randint(1, 400)
    kind = random.random()
    if kind < 0.3:
        gaps = [dt + random.expovariate(1.0) for _ in range(n)]
    elif kind < 0.6:
        gaps = [dt * (1 + random.random() * random.choice([0.1, 1, 10, 100])) for _ in range(n)]
    else:
        m, long = random.randint(0, n), random.choice([2, 5, 20, 60])
        gaps = [dt] * m + [dt * long] * (n - m)
        if random.random() < 0.5:
            gaps.reverse()
    v = neff(gaps, c)
    assert v <= bound + 1e-9
    best = max(best, v)
print("20000 random schedules with gaps of at least one day, k = 1.5:")
print("  largest N_eff found = %.4f, bound (1 + rho)/(1 - rho) = %.4f" % (best, bound))

T = 10.0
w = math.exp(-c * T)
print("N sessions at equal steps within T = 10 days, k = 1.5:   N, N_eff, w^2 N")
for N in (10, 100, 1000, 10000):
    v = neff([T / (N - 1)] * (N - 1), c)
    assert v >= w * w * N - 1e-9
    print("  %6d  %9.1f  %9.1f" % (N, v, w * w * N))
print("all checks passed")
