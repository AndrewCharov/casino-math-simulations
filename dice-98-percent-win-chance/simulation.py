import numpy as np

def play(p, players=10_000, bank=1_000, bet=100, goal=100, edge=0.01, seed=2020):
    rng = np.random.default_rng(seed)
    win = bet * ((1 - edge) / p - 1)                 # net profit of a winning roll
    bal = np.full(players, float(bank)); live = np.ones(players, bool); rolls = np.zeros(players, int)
    while live.any():
        idx = np.flatnonzero(live)
        hit = rng.random(idx.size) < p
        bal[idx] += np.where(hit, win, -bet); rolls[idx] += 1
        live[idx] = (bal[idx] < bank + goal - 1e-9) & (bal[idx] >= bet)
    reached = bal >= bank + goal - 1e-9
    return reached.mean(), np.median(bal - bank), (bal - bank).mean(), rolls.mean()

for p in (0.50, 0.75, 0.90, 0.98, 0.99):
    r, med, avg, n = play(p)
    print(f"win chance {p:.0%}: payout {0.99/p:.4f}x  reached +$100 {r:6.1%}  median {med:+8.0f}  avg {avg:+7.0f}  rolls {n:6.0f}")
