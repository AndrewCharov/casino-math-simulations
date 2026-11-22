# 98% win chance dice strategy, 10,000 players

A dice game with a 1% house edge pays `0.99 / win_chance`. At 98% a $100 bet wins $1.02 and a loss costs $100.
Plan: $1,000 bankroll, flat $100 bets, stop at +$100 or when a bet can no longer be covered.

```
python simulation.py
```

Same plan at five win chances (seed 2020): only about 21% reach +$100 at 98%, about 81% at 50%, and 0% at 99%
(where the payout is exactly 1.00x). The average loss is close to 1% of the total amount wagered in every case.

Full write-up with charts: https://boosterhand.com/lab/98-percent-win-chance-dice-strategy-simulation-10000-players/
