"""Simple options payoff simulator for a second-year undergraduate project."""

from dataclasses import dataclass

import numpy as np
import pandas as pd


@dataclass
class OptionContract:
    option_type: str
    strike: float
    premium: float
    quantity: int = 1

    def __post_init__(self):
        self.option_type = self.option_type.lower()
        if self.option_type not in {"call", "put"}:
            raise ValueError("option_type must be 'call' or 'put'")

    def intrinsic_value(self, spot):
        if self.option_type == "call":
            return max(spot - self.strike, 0.0)
        return max(self.strike - spot, 0.0)

    def expiry_pnl(self, spot):
        return (self.intrinsic_value(spot) - self.premium) * self.quantity

    def break_even(self):
        if self.option_type == "call":
            return self.strike + self.premium
        return self.strike - self.premium

    def max_loss(self):
        return self.premium * self.quantity

    def max_profit(self):
        if self.option_type == "call":
            return None
        return max(self.strike - self.premium, 0.0) * self.quantity


def generate_price_path(start_price=100.0, days=30, drift=0.0005, vol=0.015, seed=42):
    """Generate a simple random-walk stock price path."""
    rng = np.random.default_rng(seed)
    prices = [start_price]

    for _ in range(days):
        daily_return = rng.normal(drift, vol)
        next_price = max(prices[-1] * (1 + daily_return), 1.0)
        prices.append(next_price)

    path = pd.DataFrame({"Day": range(len(prices)), "Price": prices})
    path["Daily_Return"] = path["Price"].pct_change().fillna(0.0)
    return path


def format_money(value):
    if value is None:
        return "Unlimited"
    return f"{value:.2f}"


def print_contract_summary(contract):
    print(f"{contract.option_type.title()} option")
    print(f"  Strike      : {contract.strike:.2f}")
    print(f"  Premium     : {contract.premium:.2f}")
    print(f"  Break-even  : {contract.break_even():.2f}")
    print(f"  Max loss    : {format_money(contract.max_loss())}")
    print(f"  Max profit  : {format_money(contract.max_profit())}")


def build_scenario_table(start_price, call_contract, put_contract, spot_values):
    rows = []
    for spot in spot_values:
        call_pnl = call_contract.expiry_pnl(spot)
        put_pnl = put_contract.expiry_pnl(spot)
        rows.append(
            {
                "Expiry Spot": spot,
                "Stock PnL": spot - start_price,
                "Call PnL": call_pnl,
                "Put PnL": put_pnl,
                "Straddle PnL": call_pnl + put_pnl,
            }
        )
    return pd.DataFrame(rows)


def main():
    start_price = 100.0
    call = OptionContract("call", strike=100.0, premium=4.50)
    put = OptionContract("put", strike=100.0, premium=4.00)

    path = generate_price_path(start_price=start_price, days=30)
    final_spot = float(path["Price"].iloc[-1])

    print("--- SIMPLE OPTIONS PAYOFF SIMULATOR ---\n")
    print("Simulated stock path (first 10 days):")
    print(path.head(10).to_string(index=False))
    print()

    print("Contract summaries:")
    print_contract_summary(call)
    print()
    print_contract_summary(put)
    print()

    print(f"Final simulated stock price: {final_spot:.2f}")
    print(f"Stock PnL if bought at {start_price:.2f}: {final_spot - start_price:.2f}")
    print(f"Call PnL at expiry: {call.expiry_pnl(final_spot):.2f}")
    print(f"Put PnL at expiry: {put.expiry_pnl(final_spot):.2f}")
    print(f"Long straddle PnL: {(call.expiry_pnl(final_spot) + put.expiry_pnl(final_spot)):.2f}")
    print()

    scenario_spots = [70, 85, 100, 115, 130]
    table = build_scenario_table(start_price, call, put, scenario_spots)
    print("Scenario table at expiry:")
    print(table.to_string(index=False))


if __name__ == "__main__":
    main()
