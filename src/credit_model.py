"""Credit indicators, scorecard, rating and suggested limit for B2B applicants.

The scorecard is a simple, explainable policy for illustration, not a statistical model.
"""
import pandas as pd


def indicators(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["current_ratio"] = out["current_assets"] / out["current_liabilities"]
    out["quick_ratio"] = (out["current_assets"] - out["inventory"]) / out["current_liabilities"]
    out["net_debt"] = out["gross_debt"] - out["cash"]
    out["net_debt_to_ebitda"] = out.apply(
        lambda r: r["net_debt"] / r["ebitda"] if r["ebitda"] > 0 else float("inf"), axis=1)
    out["debt_to_equity"] = out["gross_debt"] / out["equity"]
    out["ebitda_margin"] = out["ebitda"] / out["revenue"]
    out["dso_days"] = out["receivables"] / out["revenue"] * 365
    out["dio_days"] = out["inventory"] / out["cogs"] * 365
    out["dpo_days"] = out["payables"] / out["cogs"] * 365
    out["cash_conversion_cycle"] = out["dso_days"] + out["dio_days"] - out["dpo_days"]
    return out


def _band(value, cuts, points):
    for cut, pts in zip(cuts, points):
        if value >= cut:
            return pts
    return points[-1]


def score(row) -> int:
    pts = 0
    pts += _band(row["current_ratio"], [1.5, 1.2, 1.0], [20, 15, 8, 0])
    pts += _band(-row["net_debt_to_ebitda"], [-1.5, -2.5, -3.5], [25, 18, 10, 0])
    pts += _band(row["ebitda_margin"], [0.15, 0.10, 0.05], [20, 14, 8, 0])
    pts += _band(-row["debt_to_equity"], [-0.5, -1.0, -2.0], [15, 10, 5, 0])
    pts += _band(-row["days_past_due_12m"], [0, -10, -30], [20, 12, 5, 0])
    return int(pts)


def rating(points: int) -> str:
    return "A" if points >= 80 else "B" if points >= 60 else "C" if points >= 40 else "D"


POLICY = {  # share of monthly revenue granted as limit, and conditions
    "A": (0.30, "Standard terms"),
    "B": (0.20, "Standard terms, annual review"),
    "C": (0.10, "Guarantee required, semi-annual review"),
    "D": (0.00, "Decline or escalate to credit committee"),
}


def evaluate(df: pd.DataFrame) -> pd.DataFrame:
    out = indicators(df)
    out["score"] = out.apply(score, axis=1)
    out["rating"] = out["score"].apply(rating)
    out["suggested_limit"] = out.apply(
        lambda r: round(r["revenue"] / 12 * POLICY[r["rating"]][0], -3), axis=1)
    out["conditions"] = out["rating"].map(lambda r: POLICY[r][1])
    return out
