import numpy as np
from itertools import product

def research(r):
    return 200_000 * np.log(1 + r) / np.log(1 + 100)

def scale(s):
    return 7 * s / 100

results = []

for r in range(0, 101):
    for s in range(0, 101 - r):
        sp = 100 - r - s
        R = research(r)
        S = scale(s)
        worst = R * S * 0.1 - 50_000
        best  = R * S * 0.9 - 50_000
        results.append((r, s, sp, worst, best, best - worst))

results.sort(key=lambda x: x[4], reverse=True)

print(f"{'R%':>4} {'S%':>4} {'Sp%':>4} {'Worst':>12} {'Best':>12} {'Range':>12}")
print("-" * 52)
for r, s, sp, worst, best, rng in results[:30]:
    print(f"{r:>4} {s:>4} {sp:>4} {worst:>12,.0f} {best:>12,.0f} {rng:>12,.0f}")