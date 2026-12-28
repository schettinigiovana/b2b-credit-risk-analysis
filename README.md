# B2B Credit Risk Analysis

An explainable credit analysis for business customers. From annual financial statements, the project calculates liquidity, leverage, profitability and working-capital indicators, scores each company, assigns a **rating from A to D**, and suggests a **credit limit and approval conditions**.

> Portfolio project built with **synthetic data**. The scorecard is an illustrative credit policy, not a statistical model.

## Indicators

| Indicator | Formula | Why it matters |
| --- | --- | --- |
| Current ratio | Current assets ÷ current liabilities | Short-term ability to pay |
| Quick ratio | (Current assets − inventory) ÷ current liabilities | Liquidity without relying on stock |
| Net debt / EBITDA | (Gross debt − cash) ÷ EBITDA | Years of operating cash flow needed to repay debt |
| Debt to equity | Gross debt ÷ equity | How leveraged the company is |
| EBITDA margin | EBITDA ÷ revenue | Operating profitability |
| Cash conversion cycle | DSO + DIO − DPO | Days of working capital the business must finance |
| Days past due (12m) | Worst delay in the last 12 months | Payment behavior |

## Scorecard and policy

Points are awarded by band for current ratio (20), net debt/EBITDA (25), EBITDA margin (20), debt to equity (15) and payment behavior (20), for a maximum of 100. Negative EBITDA gets zero points on leverage.

| Rating | Score | Suggested limit | Conditions |
| --- | --- | --- | --- |
| A | 80+ | 30% of monthly revenue | Standard terms |
| B | 60–79 | 20% of monthly revenue | Annual review |
| C | 40–59 | 10% of monthly revenue | Guarantee required, semi-annual review |
| D | < 40 | None | Decline or escalate to credit committee |

## Sample run (40 synthetic companies)

| Rating | Companies | Total suggested limit (BRL) |
| --- | --- | --- |
| A | 8 | 8,475,000 |
| B | 15 | 14,933,000 |
| C | 14 | 7,359,000 |
| D | 3 | 0 |

![Leverage vs. liquidity by rating](outputs/leverage_vs_liquidity.png)

## How to run

```bash
pip install -r requirements.txt
python data/generate_financials.py
cd src && python run_analysis.py
cd .. && pytest -q
```

Outputs: `outputs/credit_risk_report.xlsx` (summary by rating and full company analysis) and `outputs/leverage_vs_liquidity.png`.

## Stack

Python, pandas, matplotlib, openpyxl, pytest.
