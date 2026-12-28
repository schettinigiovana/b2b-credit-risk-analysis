from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from credit_model import evaluate

ROOT = Path(__file__).resolve().parents[1]


def main():
    res = evaluate(pd.read_csv(ROOT / "data" / "financials.csv"))
    cols = ["company_id", "sector", "revenue", "current_ratio", "quick_ratio", "net_debt_to_ebitda",
            "debt_to_equity", "ebitda_margin", "cash_conversion_cycle", "days_past_due_12m",
            "score", "rating", "suggested_limit", "conditions"]
    report = res[cols].round(2).sort_values("score", ascending=False)
    summary = (report.groupby("rating").agg(companies=("company_id", "count"),
                                            total_limit=("suggested_limit", "sum"))
               .reindex(list("ABCD"), fill_value=0).reset_index())

    out = ROOT / "outputs"
    out.mkdir(exist_ok=True)
    with pd.ExcelWriter(out / "credit_risk_report.xlsx") as xw:
        summary.to_excel(xw, sheet_name="Summary by rating", index=False)
        report.to_excel(xw, sheet_name="Company analysis", index=False)

    fig, ax = plt.subplots(figsize=(7, 4))
    colors = {"A": "#2e7d32", "B": "#9ccc65", "C": "#ffb300", "D": "#c62828"}
    for r, grp in report.groupby("rating"):
        ax.scatter(grp["net_debt_to_ebitda"].clip(-2, 8), grp["current_ratio"], label=f"Rating {r}",
                   color=colors[r], s=40)
    ax.set_xlabel("Net debt / EBITDA (capped at 8x)")
    ax.set_ylabel("Current ratio")
    ax.set_title("Leverage vs. liquidity by credit rating")
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(out / "leverage_vs_liquidity.png", dpi=150)
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
