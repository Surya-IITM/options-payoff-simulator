# Options Payoff Simulator - Project Explanation

## 1. Basic idea

This project explains how a simple option position behaves at expiry.

An option is a contract whose value depends on the price of the underlying stock at a future date. I kept this project at the payoff level, so the focus is on:

- what a call option does
- what a put option does
- how profit and loss change at expiry
- how to find break-even, max loss, and max profit

There is no Black-Scholes model and no machine learning in this version. The point is to keep the project easy to understand and easy to explain.

## 2. What the code does

The script has three main parts:

1. It generates a simple synthetic stock price path using a random walk.
2. It defines call and put option contracts with strike price, premium, and quantity.
3. It computes expiry payoff and compares different expiry scenarios.

## 3. Core concepts from basics

### Call option
A call option gives the buyer the right to buy the stock at a fixed strike price.

At expiry:
- if the stock price is above the strike, the call has value
- if the stock price is below the strike, the call expires worthless

### Put option
A put option gives the buyer the right to sell the stock at a fixed strike price.

At expiry:
- if the stock price is below the strike, the put has value
- if the stock price is above the strike, the put expires worthless

### Premium
The premium is the amount paid to buy the option.

Profit at expiry = intrinsic value - premium

### Intrinsic value
Intrinsic value is the immediate value of the option at expiry.

- Call intrinsic value = max(spot - strike, 0)
- Put intrinsic value = max(strike - spot, 0)

## 4. How the program works

### Step 1: Generate a stock path
The script creates a random walk starting from a chosen stock price.

Example:
- start price = 100
- after 30 days the price may end at 112.40

This is only for illustration. It is not meant to predict the market.

### Step 2: Define option contracts
The script creates:
- one call option
- one put option

Each contract has:
- strike price
- premium
- quantity

### Step 3: Compute payoff
For each expiry stock price, the script calculates:
- call PnL
- put PnL
- stock PnL
- straddle PnL

### Step 4: Print a scenario table
The table shows what happens if the stock expires at different prices.

## 5. Example

Suppose:

- stock price today = 100
- call strike = 100
- call premium = 4.50
- put strike = 100
- put premium = 4.00

### If expiry price is 115

Call:
- intrinsic value = 115 - 100 = 15
- profit = 15 - 4.50 = 10.50

Put:
- intrinsic value = 0
- profit = 0 - 4.00 = -4.00

### If expiry price is 90

Call:
- intrinsic value = 0
- profit = -4.50

Put:
- intrinsic value = 100 - 90 = 10
- profit = 10 - 4.00 = 6.00

## 6. Why this is a good project

This project is useful because it shows that I understand:

- how call and put options work
- what expiry payoff means
- how strike and premium affect profit
- how to present the result in a clean table

It is simple, but it still demonstrates the core logic behind option payoffs.

## 7. Resume-friendly summary

I built a simple options payoff simulator that generates a synthetic stock path and computes call, put, and straddle PnL at expiry.
