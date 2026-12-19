# Chenglin Chu — College Football Guarantee Games

This folder contains the final individual project for **IS310: Culture as Data**, Group B3, *The Business of College Sports*.

## Research Question

How does adding guarantee-payment evidence change the interpretation of a college football game that would otherwise be represented mainly through teams, date, location, and score?

## Final Files

- `data-essay.qmd` — publication-ready final data essay
- `guarantee_games.csv` — final 50-record custom dataset
- `check_dataset.py` — consistency checks for the custom dataset
- `validation_output.txt` — saved results from the custom-data checks
- `cfbd_audit.md` — write-up of the CollegeFootballData audit
- `cfbd_schema_audit.csv` — field-by-field comparison with the documented CFBD Games schema
- `cfbd_audit.py` — reproducible audit script
- `cfbd_audit.ipynb` — notebook reproducing the main audit summaries and figures
- `images/payout_evidence_counts.png` — financial-evidence summary
- `images/cfbd_field_coverage.png` — CFBD schema-audit summary
- `milestone2.md` — earlier project documentation and process history
- `instructor_feedback_milestone2.md` — instructor feedback retained for project history

## Custom Dataset

`guarantee_games.csv` contains **50** purposively selected 2024 games in which an FBS home team played an FCS visitor and public evidence described a payout or guarantee.

Current evidence coverage:

- **49** records with a reported payout amount
- **2** records with a contract-based amount
- **0** records with independent actual-payment evidence
- **0** score-difference errors
- **0** rows outside the FBS-home/FCS-away scope
- **0** duplicate games

A blank financial field means the information was **not verified from the available public evidence**. It should not be interpreted as zero.

## Two Transformation Steps

1. **Cultural materials → working representation:** schedules, official box scores, sports reporting, school announcements, and contract-based reporting were reviewed and connected game by game.
2. **Working representation → structured data:** sporting facts, payout evidence, source provenance, and uncertainty were separated into documented CSV fields.

The key interpretive choice was to keep `reported_amount_usd`, `contract_amount_usd`, and `actual_payment_evidence` separate.

## CollegeFootballData Audit

The audit compares the custom schema with the official CFBD Games schema. Of 21 custom fields:

- **8** have direct equivalents;
- **1** is derivable;
- **2** are partial matches;
- **10** have no direct counterpart.

The audit treats this as a representational difference, not an API error. CFBD is designed to represent the sporting event; the custom dataset adds financial evidence, provenance, and uncertainty.

## Reproduce the Checks

From the `Chenglin/` folder:

```bash
python check_dataset.py
python cfbd_audit.py
```

To reproduce the notebook analysis, open and run `cfbd_audit.ipynb` in Jupyter.

## Sources and Provenance

The custom dataset uses public reporting and official game sources preserved in the CSV itself. Important source types include HERO Sports payout reporting, FBSchedules contract-based reporting, and official university athletics records.

The audit uses the official CollegeFootballData Games API documentation:

<https://apinext.collegefootballdata.com/api/games>

## Limitations

This is a purposive 50-game sample, not a representative sample of all 2024 FBS–FCS games. Most payout values are reported rather than contract-verified, and no row currently has independent evidence of a completed transfer. The CFBD audit is primarily schema-level and does not claim live API matching for all 50 games.

## Reuse

The group repository license applies:

- original code: **MIT License**
- original data and documentation: **CC BY 4.0**
- third-party source material remains subject to its original rights and terms

When reusing the dataset, preserve the source URLs and uncertainty fields so reported amounts are not silently converted into confirmed payments.
