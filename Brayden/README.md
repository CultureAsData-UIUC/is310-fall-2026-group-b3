# Big Ten Athletic Revenue and Financial Reporting

**Brayden Levinson** · IS 310, Group B3 · 2024–25 season

This project compares how two public sources, the federal **EADA** database and the **Knight-Newhouse** College Athletics Database, report money coming into and going out of all 18 Big Ten athletic departments. The two often disagree. This folder documents where they differ, traces selected figures back to the universities' own NCAA filings, and explains why a gap between sources isn't automatically an error.

👉 **Start here:** [`big_ten_finance_final.csv`](big_ten_finance_final.csv)

---

## What's in this folder

| File | What it is |
|---|---|
| [Final dataset](big_ten_finance_final.csv) | 108 records: 18 schools × 6 measures |
| [Knight-Newhouse revenue audit](knight_revenue_sources.csv) | 128 revenue category amounts from 16 published school profiles |
| [Filing checks](filing_checks.csv) | Page-level checks against original university filings |
| [Case review](case_review.md) | Six school case studies explaining specific gaps |
| [Analysis notebook](finance_analysis.ipynb) | Offline analysis of the final data |
| [Build script](build_final.py) | Rebuilds the final CSVs from saved sources |
| [Milestone 2 write-up](milestone2.md) | Original plan and first audit |
| [Initial dataset](big_ten_2024_25.csv) and [check output](validation_output.txt) | First version of the data and its extraction checks |
| [AI use log](ai-chat-log.md) and [change summary](changed.txt) | How AI was used, who did what, and what changed |

---

## Run the code

Run these from inside the `Brayden` folder. You need Python 3.9 or newer; no extra packages are required.

```bash
python3 check_dataset.py        # check the saved data
python3 build_final.py --check  # confirm the final CSVs rebuild exactly
```

Other options:

- **Regenerate the final CSVs:** `python3 build_final.py`
- **Rebuild the initial dataset from archived responses:** `python3 collect_big_ten.py --offline --output reproduced.csv`
- **Open the notebook:** in VS Code or Jupyter, choose a Python 3 kernel and run the cells in order.

> **Note:** The live collector can pull newer data than this edition used. To reproduce these results, use the included snapshots.

---

## How to read the data

Each row in the final dataset is **one school, one reporting period and one measure**.

**The six measures**

1. Department revenue
2. Department expenses
3. Football revenue
4. Football expenses
5. Revenue assigned to teams (EADA line 12)
6. Revenue not assigned to any team (EADA line 13)

**Don't add these together.** Football is already included in department totals, and lines 12 and 13 already add up to department revenue.

**Key columns**

| Columns | Meaning |
|---|---|
| `school`, `unit_id`, `reporting_year`, `measure` | School name, federal ID and the record key |
| `eada_amount_usd`, `knight_amount_usd`, `knight_minus_eada_usd` | Amounts in whole US dollars. A positive difference means Knight-Newhouse reports more. A difference is only calculated when both values exist. |
| `eada_period_start`, `eada_period_end`, `eada_survey_year`, `knight_year` | Exact EADA reporting dates and each source's year label. Knight-Newhouse's fiscal year label alone doesn't confirm its start date. |
| `eada_screen`, `eada_field`, `knight_chart_id`, `knight_chart_title` | Where each figure appears in its original source |
| `eada_url`, `knight_url`, retrieval timestamps | Source links and when each was saved. Live links may now show a newer year. |
| `comparison_status` | **Comparable with caution** when both sources give a figure; **not comparable** when one is missing |
| `eada_status`, `knight_status` | Whether a value was reported, unavailable, missing a chart or has no matching category |

**Blanks vs. zeros**

- A **blank** means the value wasn't available. Its status column says why.
- A **zero** is a real reported amount. The Knight-Newhouse audit contains 16 genuine $0 category entries.

The filing checks list the document, page, row, amount, what was compared and the result for each check. Open all tables as UTF-8 CSV files.

---

## Demo walkthrough

1. Open the [filing checks](filing_checks.csv) and follow **Illinois's revenue** to page 92 of its NCAA filing.
2. Compare **Northwestern's missing Knight-Newhouse chart** with a **reported $0** in Penn State's funding categories. One is missing data; the other is a real value.

---

## Reuse and citation

Please cite:

> Levinson, B. (2026). *Big Ten athletic revenue and financial reporting*. IS 310, Group B3.

Include the revision or dated folder you used, and credit the original sources: the federal EADA data, the Knight-Newhouse College Athletics Database and the universities' own filings.

No group license had been chosen at the time of this revision. Check the rights before sharing copies of the original profile snapshots.
