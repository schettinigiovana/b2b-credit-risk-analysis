"""Generate fictitious annual financial statements (BRL) for B2B credit applicants."""
import random
from pathlib import Path

import pandas as pd

SECTORS = ["Logistics", "Technology", "Food", "Services", "Retail", "Engineering"]


def main(n=40, seed=11):
    rng = random.Random(seed)
    rows = []
    for i in range(1, n + 1):
        revenue = rng.randint(3, 120) * 1_000_000
        cogs = revenue * rng.uniform(0.45, 0.80)
        opex = revenue * rng.uniform(0.08, 0.25)
        ebitda = revenue - cogs - opex
        current_assets = revenue * rng.uniform(0.15, 0.45)
        inventory = current_assets * rng.uniform(0.0, 0.4)
        receivables = revenue * rng.uniform(0.05, 0.25)
        current_liabilities = current_assets / rng.uniform(0.6, 2.4)
        cash = current_assets * rng.uniform(0.05, 0.30)
        gross_debt = max(0.0, ebitda) * rng.uniform(0.0, 5.0) + revenue * rng.uniform(0.0, 0.1)
        equity = revenue * rng.uniform(0.05, 0.6)
        payables = cogs * rng.uniform(0.05, 0.20)
        rows.append({
            "company_id": f"CO-{i:03d}", "sector": rng.choice(SECTORS),
            "revenue": round(revenue), "cogs": round(cogs), "ebitda": round(ebitda),
            "cash": round(cash), "receivables": round(receivables), "inventory": round(inventory),
            "current_assets": round(current_assets), "current_liabilities": round(current_liabilities),
            "payables": round(payables), "gross_debt": round(gross_debt), "equity": round(equity),
            "days_past_due_12m": rng.choice([0, 0, 0, 5, 10, 20, 45, 90]),
        })
    out = Path(__file__).with_name("financials.csv")
    pd.DataFrame(rows).to_csv(out, index=False)
    print(f"{n} synthetic companies written to {out}")


if __name__ == "__main__":
    main()
