# Abhinav | IS 310 Milestone 2

This folder has my spending data for our group project, *The Business of College Sports*. I wanted to compare what Big Ten schools report spending and see what those totals tell us about where the money goes.

## What's in the folder

- `athletic_spending.csv` is my main dataset, with 122 records.
- `source_checks.csv` has 50 public-table checks and 36 coaching salary comparisons.
- `check_dataset.py` checks the saved CSV files and calculates a few comparisons.
- `validation_output.txt` has the results from the script.
- `milestone2.md` explains my data choices, findings and source checks.
- `ai-use-log.md` explains how I used ChatGPT.

## Running the checks

Open the `Abhinav` folder in VS Code. Then run:

```bash
python3 check_dataset.py
```

You don't need to install any extra Python packages. Keep both CSV files in the folder when you run the script.

## How I organized the data

The dataset has four groups. I used `analysis_subset` so I wouldn't mix spending totals that cover different things.

| Group | Records | What I compared |
|---|---:|---|
| `department_categories` | 24 | The same 12 categories for Illinois and Purdue in 2024 |
| `football_total` | 26 | Total football expenses for 13 schools in 2023 and 2024 |
| `football_coaching_compensation` | 36 | Football coaching pay at six schools from 2020 through 2025 |
| `department_expense_totals_2025` | 36 | EADA and Knight-Newhouse department expenses for all 18 Big Ten schools |

Some of these amounts overlap, so I don't add all the rows together. I also leave unavailable amounts blank instead of turning them into zero. The 2020–2025 coaching figures are in regular, unadjusted dollars.

Most of the spending figures came from Knight-Newhouse. I used our group's shared data for the EADA and Knight-Newhouse 2025 expense comparison. Each CSV row has a source link.

## Which columns I added

The amounts, years and published category names come from the sources. I added `analysis_subset` to keep the different comparisons separate. The checks are recorded in `source_checks.csv` instead of repeating the same notes in the main dataset.

The columns `payer_actor`, `recipient_or_beneficiary`, `interpretation`, `financial_relationship` and `interpretive_limit` are my explanations of what the categories seem to include. They're not facts reported directly by the universities. The `ncaa_report_lines` column uses Knight-Newhouse's explanation of which NCAA lines go into each category.

## What I've checked

My 50 saved public-table checks match the CSV. I also checked the 36 football coaching salary figures against the published Knight-Newhouse tables, and they matched.

For the closer audit, I checked two Illinois 2024 categories against the original NCAA report. I used the NCAA line figures shown by Extra Points to compare all 12 Purdue 2024 categories. Those match too, but the Purdue figures are from a secondary site rather than a copy of the original NCAA PDF.

I also checked Illinois's FY2025 Knight-Newhouse total against its original NCAA statement. The $189,859,538 total matches. EADA reports $174,612,181, a difference of $15,247,357. The two reports follow different rules, and I haven't found the exact expense-level explanation for the difference.

I checked every dataset row against Big Ten membership for its fiscal year. All 122 rows belong to schools that were members in the year shown. The earlier comparison groups are still selected samples rather than complete conference totals.

## Limits of the audit

I checked all 12 Purdue categories against the expense lines published by Extra Points, but I didn't have access to Purdue's original NCAA athletics PDF. That means this is a secondary-source comparison, not a direct check of the original report.

For Illinois in 2025, I traced both expense totals to their published sources. I still can't explain exactly which expense accounts make up the $15,247,357 difference between EADA and Knight-Newhouse. The two systems have different reporting rules, so I kept both figures and left the cause unresolved.

The script checks the figures saved in this folder. It doesn't open live reports or independently verify the universities' accounting records. The full explanation is in `milestone2.md`.
