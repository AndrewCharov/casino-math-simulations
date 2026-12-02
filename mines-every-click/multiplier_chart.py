"""Exact Mines multiplier chart for a 5x5 board: payout after k safe clicks with m mines at a given RTP.
Full table with explanation: https://boosterhand.com/guides/mines-multiplier-chart/"""
from math import comb

def survive(m, k, tiles=25):
    return comb(tiles - m, k) / comb(tiles, k) if k <= tiles - m else 0.0

def multiplier(m, k, rtp=0.99):
    p = survive(m, k)
    return rtp / p if p else None

if __name__ == "__main__":
    clicks = [1, 2, 3, 5, 10, 15]
    print("mines | " + " | ".join(f"{k} clicks" for k in clicks))
    for m in (1, 2, 3, 5, 10, 15, 20, 24):
        row = [f"{multiplier(m, k):,.2f}x" if multiplier(m, k) else "-" for k in clicks]
        print(f"{m:5} | " + " | ".join(row))
