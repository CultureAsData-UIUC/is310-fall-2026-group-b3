# Big Ten athletic revenue and financial reporting

Brayden Levinson | IS310, Group B3 | 2024-25

Start with the [data essay](data-essay.md) or [final dataset](big_ten_finance_final.csv).

| File | Purpose |
|---|---|
| [Final CSV](big_ten_finance_final.csv) | 108 records across 18 schools and six measures. |
| [Knight revenue audit](knight_revenue_sources.csv) | 128 category amounts from 16 published profiles. |
| [Filing ledger](filing_checks.csv) and [case review](case_review.md) | Page-level checks and six school cases. |
| [Notebook](finance_analysis.ipynb) and [builder](build_final.py) | Offline analysis and reproduction. |
| [Milestone 2](milestone2.md), [initial CSV](big_ten_2024_25.csv) and [check output](validation_output.txt) | Original plan, data and extraction evidence. |
| [AI assistance](ai-chat-log.md) and [change summary](changed.txt) | Provenance, author roles and milestone review. |

## Run the code

From the Brayden folder, run these commands with Python 3.9 or newer. They use built-in libraries.

```bash
python3 check_dataset.py
python3 build_final.py --check
```

Run `python3 build_final.py` to regenerate both final CSVs. To rebuild the initial dataset with the archived responses, use `python3 collect_big_ten.py --offline --output reproduced.csv`. The live collector can refresh inputs, so use the included snapshots for this edition. In VS Code or Jupyter, open the notebook, choose a Python 3 kernel and run the cells in order.

## Read the data

Each final row represents one federal institution ID, one study period and one measure. The initial four measures are department revenue, department expenses, football revenue and football expenses. The expansion adds revenue assigned to teams and revenue left unallocated on EADA summary lines 12 and 13. Football is already inside department activity. Lines 12 and 13 already add to department revenue.

| Columns | Meaning |
|---|---|
| school, unit_id, reporting_year, measure | School label, federal ID and record key. |
| eada_amount_usd, knight_amount_usd, knight_minus_eada_usd | Whole current US dollars. Positive difference means Knight reports more. A difference needs both values. |
| eada_period_start, eada_period_end, eada_survey_year, knight_year | Exact EADA dates and source labels. Knight's fiscal ending year alone cannot establish its start date. |
| eada_screen, eada_field, knight_chart_id, knight_chart_title | Original source locator and displayed title where available. |
| eada_url, knight_url, and retrieval timestamps | Source URLs and archived retrieval times. Live URLs can advance to a different year. |
| comparison_status | Comparable with caution when there is a broad numeric pair. Not comparable when a counterpart is absent. |
| eada_status, knight_status | Reported, field/value unavailable, missing athletics chart, missing football revenue chart or no equivalent category. |

The Knight audit has one row per school and published revenue category. There are 16 genuine zero-dollar category entries. A blank in the custom table has its own status. An explicit zero is a reported amount. The filing ledger gives the linked document, page, row, amount, comparison basis and outcome. Open all tables as UTF-8 CSVs.

## Reuse

Cite Brayden Levinson (2026), *Big Ten athletic revenue and financial reporting*, IS310 Group B3, and the revision or dated folder used. Credit the federal EADA data, Knight-Newhouse and the original university filings. No group license was available at the reviewed revision. Check rights before redistributing original profile snapshots. For the class demo, follow the Illinois revenue amount to page 92 of the filing, then compare an absent Northwestern chart with a reported zero in Penn State's funding categories.
