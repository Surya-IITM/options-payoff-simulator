# Options Payoff Simulator

I built this as a small options project to understand how option payoffs work.

It includes:
- call and put payoff calculations at expiry
- break-even, max loss, and max profit for long option positions
- a simple random-walk stock price path
- scenario tables comparing stock, call, put, and straddle payoffs

I kept it at the payoff level instead of moving into heavier pricing models.

## How to run

```bash
cd options-payoff-simulator
python3 options_pricing_xgb.py
```

## What it does

- Generates a simple synthetic stock price path
- Prints summaries for a call and a put option
- Shows the expiry PnL for stock, call, put, and straddle positions
- Prints a small scenario table for different expiry prices
