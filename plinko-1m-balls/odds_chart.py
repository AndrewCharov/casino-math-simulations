"""Exact Plinko slot probabilities: C(n, k) / 2^n for n rows.
Tables for 8, 12 and 16 rows: https://boosterhand.com/guides/plinko-odds-chart/"""
from math import comb

def slot_odds(rows):
    return [comb(rows, k) / 2 ** rows for k in range(rows + 1)]

if __name__ == "__main__":
    for n in (8, 12, 16):
        p = slot_odds(n)
        print(f"{n} rows: edge 1 in {1 / p[0]:,.0f}, centre {p[n // 2]:.2%}")
