import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from credit_model import evaluate, rating  # noqa: E402

STRONG = dict(company_id="X", sector="Tech", revenue=12_000_000, cogs=6_000_000, ebitda=2_400_000,
              cash=1_000_000, receivables=1_000_000, inventory=200_000, current_assets=3_000_000,
              current_liabilities=1_500_000, payables=600_000, gross_debt=1_000_000, equity=4_000_000,
              days_past_due_12m=0)


def test_strong_company_gets_a():
    res = evaluate(pd.DataFrame([STRONG])).iloc[0]
    assert res["rating"] == "A"
    assert res["suggested_limit"] == 300_000


def test_negative_ebitda_is_penalized():
    weak = dict(STRONG, ebitda=-100_000, days_past_due_12m=90, current_liabilities=4_000_000)
    assert evaluate(pd.DataFrame([weak])).iloc[0]["rating"] in {"C", "D"}


def test_rating_bands():
    assert [rating(p) for p in (85, 65, 45, 10)] == ["A", "B", "C", "D"]
