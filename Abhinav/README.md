# Big Ten athletic spending

Abhinav Penaganti | IS 310, Group B3 | December 18, 2026

[Read the data essay](data-essay.qmd) · [Open the spending data](athletic_spending.csv) · [Follow the calculations](spending_analysis.ipynb)

I wanted to know where athletic departments spend their money. I compared figures from Knight-Newhouse with university financial reports and the federal Equity in Athletics Disclosure Act (EADA) database. I started with a puzzling result. One table showed a 100% drop in Purdue football spending, even though another page showed almost no change.

## Files

| File | What you'll find |
|---|---|
| [athletic_spending.csv](athletic_spending.csv) | The 122 spending records, the original labels and links, and my notes about each category. |
| [source_checks.csv](source_checks.csv) | Comparisons for 50 table entries and 36 coaching figures, linked by `record_id`. One of the 50 compares a blank with an unavailable entry. |
| [report_lines.csv](report_lines.csv) | The 22 line items and totals behind the essay, with the school, year, scope, source and page where available. |
| [spending_analysis.ipynb](spending_analysis.ipynb) | Year-to-year comparisons, report arithmetic, missing amounts and the [facilities chart](images/facilities.png). |
| [check_dataset.py](check_dataset.py) | Checks the three CSVs and writes [validation_output.txt](validation_output.txt). |
| [milestone2.md](milestone2.md) | Earlier decisions, sources, detailed category definitions and the Purdue comparison. |
| [instructor_feedback_milestone2.md](instructor_feedback_milestone2.md) | Original instructor feedback on the earlier sample. |
| [ai-use-log.md](ai-use-log.md) | How I used ChatGPT and which checks support the results. |

## How to run the project

1. Keep the files together. Open a terminal in `Abhinav` and run `python3 check_dataset.py`. This uses only Python's standard library. The script rewrites `validation_output.txt` and exits with an error if a check fails.
2. Open `spending_analysis.ipynb` in Jupyter or VS Code. Select a Python 3 kernel and run the cells from the top. The calculations use the standard library. The last code cell uses Matplotlib to recreate the chart. If needed, install Matplotlib in the kernel's environment with `python3 -m pip install matplotlib`.
3. The optional profile check reads six saved Knight-Newhouse pages in [the group's source folder](https://github.com/CultureAsData-UIUC/is310-fall-2026-group-b3/tree/main/Brayden/source_cache). Without the sibling folder, the notebook skips only this check. No live requests are required.
4. For an HTML copy, run `quarto render data-essay.qmd` from this folder with Quarto installed. The essay uses the saved figure. Run the notebook again if you change the data, then check the printed results against the essay.

## What one row means

One row records one school's amount for one fiscal year, category and source. A blank amount means the source view lacked a value. A reported zero stays zero. All amounts use current US dollars for each year, without inflation adjustment.

| `analysis_subset` | Rows | Why these records belong together |
|---|---:|---|
| `department_categories` | 24 | The same 12 FY2024 categories for Illinois, my school, and Purdue, another public Big Ten school in the same report. |
| `football_total` | 26 | The original table covered 13 Big Ten programs in FY2023 and FY2024. Only 12 had both amounts. |
| `football_coaching_compensation` | 36 | Six continuing members with six years of football coaching data each, FY2020 through FY2025. |
| `department_expense_totals_2025` | 36 | One attempted observation for each of 18 schools in each system, EADA and Knight-Newhouse. Both published totals for 16 schools. |

Choose one subset before calculating a total or change. Football coaching costs appear inside football and department expenses. The two FY2025 sources describe the same programs. Adding the four samples would count some spending more than once.

## Column guide

| Fields | Origin and meaning |
|---|---|
| `school`, `fiscal_year`, `category`, `amount_usd`, `share_pct` | School, reporting year, published category, whole dollars and the published percentage of department expenses where shown. A share of 28.13 means 28.13%. |
| `source`, `source_url`, `period_start`, `period_end` | Source attribution and dates where the source gave them. A fiscal year label alone does not guarantee matching dates. |
| `record_id`, `analysis_subset`, `value_status` | My identifier, comparison group and label for whether the source displayed an amount. Keep the identifier as text. |
| `ncaa_report_lines` | My mapping from [Knight-Newhouse's definitions](https://knightnewhousedata.org/about-the-data) to NCAA report lines. The football coaching rows now include lines 22, 23 and 41A. Their dollar values are unchanged. |
| `payer_actor`, `recipient_or_beneficiary`, `interpretation`, `financial_relationship`, `interpretive_limit` | My reading of who might pay or benefit and which details the total leaves out. These labels do not identify individual transactions. |

In `source_checks.csv`, `check_type` identifies the table or chart. The two source-value columns preserve the comparison amounts and shares. `result` records the outcome and `source_url` points to the published view. The FY2025 department rows come from [Group B3's finance comparison](https://github.com/CultureAsData-UIUC/is310-fall-2026-group-b3/blob/main/Brayden/big_ten_finance_final.csv). Match on the source URL and the total athletic expenses measure. These 36 records are separate from the 86 saved transcription checks.

In `report_lines.csv`, use the school, year, scope and line together. School names are shortened to Illinois and Purdue. Treat the line as text to retain 35A and 41A. The football and non-program-specific overhead amounts already sit inside the department total on line 35. Keep the scopes separate. The FY2025 Illinois statement uses dashes for lines with no amount in the relevant column, recorded here as zero. The description is a short label. The evidence, PDF page and source URL identify the underlying document or saved secondary comparison.

## Where the evidence stops

- The [Purdue football profile](https://knightnewhousedata.org/fbs/big-ten/purdue-university) shows a FY2024 amount absent from the [two-year table](https://knightnewhousedata.org/reports/3c45c499). I left record ABHI-055 blank and calculated the profile comparison separately.
- Purdue's FY2024 department line items come from the earlier secondary comparison. The [Extra Points listing](https://library.extrapointsmb.com/view/6663) requires paid access to view the report. I did not inspect the original Purdue PDF.
- The Illinois FY2025 expense totals differ by $15,247,357. The [university statement](https://fightingillini.com/documents/download/2026/2/13/FY25_AUP_-_Final_6_30_25.pdf#page=21) supports the Knight-Newhouse figure. I don't have the accounting detail to reconcile the gap.
- The 13-school sample predates expansion. Oregon, UCLA, USC and Washington joined in August 2024, during FY2025. The saved Knight-Newhouse profiles for Northwestern and USC lack FY2025 expense figures. Both schools appear in EADA.

## Reuse and citation

Under the [Group B3 license](https://github.com/CultureAsData-UIUC/is310-fall-2026-group-b3/blob/main/LICENSE), original code uses MIT and original writing, figures and data contributions use CC BY 4.0. Credit the authors, preserve the applicable notices and describe changes. Source reports and third-party records retain their own terms.

Penaganti, A. (2026, December 18). *What Big Ten spending numbers leave out* [Data essay, dataset and notebook]. IS 310, Group B3, University of Illinois Urbana-Champaign. [Project folder](https://github.com/CultureAsData-UIUC/is310-fall-2026-group-b3/tree/main/Abhinav).
