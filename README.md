# Sample Superstore Sales & Profit Analysis

End-to-end data analytics project combining **Google Sheets** (cleaning, Pivot Tables, Bar/Column Chart) with **Python (`pandas`) + SQLite (`sqlite3`)** (region-wise margins, loss-making sub-categories, CSV exports).

## Project Structure
- `SampleSuperstore 2.csv` — Source retail orders dataset
- `main.py` — Loads CSV into an in-memory SQLite database, runs SQL aggregations, prints summaries, and exports CSV reports
- `requirements.txt` — Python dependencies (`pandas`)
- `region_summary.csv` — Region-wise sales, profit, and profit margin %
- `loss_subcategories.csv` — Sub-categories with negative total profit and average discount %

## How to Run
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
'''

## Key Findings
- **Overall:** ~$2.30M total sales, ~$286.4K total profit (~12.47% profit margin)
- **Regions:** West leads in profit margin (14.94%, $108,418.45); Central has high sales ($501,239.89) but the lowest margin (7.92%, $39,706.36)
- **Loss-Making Sub-Categories:** Tables (-$17,725.48 at 26.1% avg discount), Bookcases (-$3,472.56 at 21.1% avg discount), and Supplies (-$1,189.10 at 7.7% avg discount)

## Recommendations
- Audit discounting and shipping/cost structures on Tables and Bookcases before running promotions
- Investigate margin leakage in the Central region despite strong top-line revenue
- Protect inventory and demand generation for high-margin categories (led by Technology)