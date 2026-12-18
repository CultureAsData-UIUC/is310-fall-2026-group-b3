# Vedant Patel: From Valuation to Contract

**Course:** IS 310 Culture As Data, Fall 2026, Group B3
**Question:** How do On3, Spotrac and Over the Cap describe the same 2025 NFL Draft prospect, and what do those numbers measure?

I follow the first 50 picks of the 2025 NFL Draft from their last college year (2024 to 25) into the NFL. For each player I put the On3 NIL valuation next to the contract figures Spotrac and Over the Cap report. The two datasets in this folder are:

* **Created dataset:** `data/nfl_2025_draft_valuation_to_contract.csv`, one row per player, built from three public sources.
* **Audited dataset:** the On3 NIL valuation, and the agreement between Spotrac and Over the Cap. The audit evidence is in `data/source_checks.csv`, `code/validation_output.txt` and `notebooks/valuation_to_contract_audit.ipynb`.

They speak to each other through one shared player and one shared question. The On3 number is an estimate of an athlete's market value made before the draft. The contract numbers are what a team agreed to pay. The dataset keeps them in separate columns so they are never treated as the same thing.

## Files

| Path | What it is |
| :--- | :--- |
| `data-essay.qmd` | The data essay |
| `data/nfl_2025_draft_valuation_to_contract.csv` | Final custom dataset, 50 rows |
| `data/field_dictionary.csv` | For every column: its source, the label the source uses, what it measures, and its missing value rule |
| `data/source_checks.csv` | One row per player per compared field, 182 rows |
| `data/source_cache/` | Raw copies of what each source returned, plus the Wikipedia pick list |
| `code/build_dataset.py` | Builds the CSV and the checks file from the cache |
| `code/check_dataset.py` | Independent validation, writes `code/validation_output.txt` |
| `audit.md` | Audit write-up in the five layers: provenance, structure, transformation, coverage, interpretation |
| `notebooks/valuation_to_contract_audit.ipynb` | Audit tables, tests and the two figures |
| `images/` | Figures used in the essay |
| `ai-chat-log.md` | Log of my process, my decisions, and what I checked myself |

To rebuild everything, run from this folder: `python3 code/build_dataset.py`, then `python3 code/check_dataset.py`, then open the notebook.

## Sources and collection

I collected all pages on December 11, 2026. Each row stores a URL for each source and the collection date.

| Source | What I took | How |
| :--- | :--- | :--- |
| Wikipedia, 2025 NFL draft | Pick, player, position, college for picks 1 to 100 (picks 1 to 50 used) | Copied from the draft table and checked for a continuous 1 to 100 |
| On3 player NIL profile and On3 draft page | Status label, valuation, last updated date, followers, NIL 100 rank, and the draft page value | Read from the data each page loads, using a browser |
| Spotrac player page | Contract total, signing bonus, full guarantee, career earnings | Read from the contract panel of each player page |
| Over the Cap player page | Contract total, prorated bonus rows, fully guaranteed, cash earned to date | Read from the contract table and the Contract History table of each player page |

The raw returns are saved in `data/source_cache/` so every CSV value can be traced back to what the source said that day. The cohort is the first 50 picks, not a sample. Rounds 1 and 2 are included. I chose it because it matches the 2024 to 25 season that my group members use for their datasets, and because On3 profiles for players who have left college still show their last college era valuation.

## Transformation steps

The material is three public web pages per player. It becomes structured data in two steps.

1. **Material to working representation.** For each player, I ran a script that read the data each page loads (On3) or the text of the contract panel (Spotrac) or contract tables (Over the Cap) and saved the raw result unchanged in `data/source_cache/`.
2. **Working representation to structured data.** My script `code/build_dataset.py` joins the three sources on draft pick, keeps blanks as blanks, converts On3's timestamp to a date, sums Over the Cap's yearly bonus rows, and computes Spotrac minus Over the Cap. `code/check_dataset.py` then re-reads the raw files and compares them with the CSV.

## How the two datasets connect

The created dataset puts On3, Spotrac and Over the Cap values for the same player side by side. The audit asks what each of those values claims and whether the sources agree. The shared question is what a dollar figure next to a named player is actually saying. The audit findings explain how to read the created dataset, and the created dataset supplies the records the audit checks.

## Fields

Dollar fields are whole US dollars. A missing value is a blank cell. It is never zero.

| Field | Meaning |
| :--- | :--- |
| `overall_pick`, `round` | Draft position |
| `player`, `position`, `college` | From the Wikipedia draft table |
| `team_spotrac` | Team Spotrac lists for the player on December 11, 2026 |
| `on3_profile_url` | On3 NIL profile page |
| `on3_status` | On3's label as shown: Final, Normal, Private or Pending. I could not find a definition for these labels on On3's methodology page, so I report them as given |
| `on3_profile_valuation_usd` | On3 valuation shown on the player's profile. Blank when the profile shows none |
| `on3_draft_page_valuation_usd` | Value for the same player on On3's 2025 draft page. Only collected for picks 1 to 32 |
| `on3_draft_page_status` | `value shown`, `no value shown`, or `not collected` (picks 33 to 50) |
| `on3_valuation_last_updated` | Date On3 says the valuation last changed |
| `on3_followers`, `on3_nil100_rank` | As shown on the profile. Blank when absent |
| `spotrac_name`, `spotrac_url` | Name used by Spotrac, and the player page |
| `spotrac_contract_total_usd` | Total contract value. Spotrac labels this "Base Cash Value" |
| `spotrac_signing_bonus_usd` | Signing bonus as Spotrac reports it |
| `spotrac_full_guarantee_usd` | Spotrac's "Full Guarantee" |
| `spotrac_career_earnings_usd` | Spotrac's "Career Earnings" from the player header. The same number appears as "2 Year Cash" in the contract panel (confirmed for two players). It differs from Over the Cap's cash earned to date for every player, so the two are not the same measure |
| `otc_name`, `otc_url` | Name used by Over the Cap, and the player page |
| `otc_contract_total_usd` | Contract value from the Contract History "Drafted" row |
| `otc_prorated_bonus_sum_usd` | Sum of the Prorated Signing Bonus column over the contract years. Over the Cap does not show one signing bonus figure on the page I read, so I summed the rows. See limits |
| `otc_fully_guaranteed_usd` | Over the Cap's fully guaranteed amount |
| `otc_cash_earned_to_date_usd` | Cash earned to date as of the retrieval date |
| `diff_*_usd` | Spotrac minus Over the Cap for total, bonus and guarantee |
| `audit_flags` | Semicolon separated flags set by the build script, for example `on3_value_on_draft_page_only` or `guarantee_differs` |
| `*_retrieved` | Collection date for each source |

## What each number measures

The reason the columns are kept apart:

* The **On3 valuation** is a company's estimate of market value. On3's methodology page says that before July 1, 2026 it was a proprietary algorithm, and that since then it is a deal based model meant to reflect current player contract value. The page does not say what happens to older valuations. Every valuation in this dataset was last updated between December 2024 and February 2025, so each one predates the change.
* The **contract total** is what the team and player agreed to, which for a first round rookie is largely fixed by the draft slot.
* **Signing bonus** and **guaranteed money** are parts of that contract. They are not the total, and the two sites do not always define them the same way.
* **Cash earned** is money paid so far. It grows every week of the season.

## Interpretive decisions

1. A blank On3 value is a blank. I did not impute, and I did not use the draft page value to fill the profile value. Where the two pages disagree I keep both and flag the row.
2. I did not compute contract divided by valuation inside the dataset. The notebook shows that ratio ranges from about 8 to about 68, which is why it should not be treated as a measure.
3. I use a tolerance of $100 to separate rounding from disagreement between Spotrac and Over the Cap. This threshold is my own choice. The `diff_*` columns keep the exact amounts so someone else can pick another threshold.
4. My first version of the Spotrac field was called "career earnings" and I treated it as earned to date. I later found Spotrac shows the same number as "2 Year Cash" in its contract panel, and it is $1.2 million to $3.1 million higher than Over the Cap's cash earned to date for all 50 players. I keep Spotrac's own header label as the column name and never compare it with Over the Cap's figure as if they measured the same thing.
5. Name differences across sources (for example Cam Ward and Cameron Ward, Tyleik Williams and Tyliek Williams) are kept as the source wrote them in `spotrac_name` and `otc_name`. I confirmed identity by draft position and team, not by spelling.

## Checks

`code/check_dataset.py` re-reads the raw cache and compares it with the CSV. It confirms 50 rows with picks 1 to 50, no zero or negative dollar values, every CSV value equal to the raw cached value, difference columns recomputed, Over the Cap draft position matching the pick for all 50, and On3 profile slugs matching the player names. The output is in `code/validation_output.txt`.

These checks show the CSV carries what the sources said on the collection date. They do not show the sources are right. For that, I compared selected records against the live pages. The records I checked are listed in `ai-chat-log.md`.

## Limits

* **Not a sample.** The first 50 picks are the most visible players in the draft. Nothing here applies to later rounds or to undrafted players.
* **A snapshot.** The pages change. On3 changed its model in July 2026, and contract and cash figures update during the season. Everything here is as of December 11, 2026.
* **On3 gaps.** 12 of 50 players have no valuation on their profile. Two profiles are labeled Pending. On3 says athletes without a valuation lack enough information for one yet, but I could not find why the others are blank.
* **Draft page coverage.** I collected the On3 draft page value only for picks 1 to 32, so the profile against draft page comparison covers 32 players.
* **Over the Cap bonus.** My Over the Cap bonus figure is a sum of yearly prorated amounts. Mykel Williams shows a $734,118 gap against Spotrac while the contract totals match, Over the Cap's yearly bonus amounts are $3,695,155 in the first year and $3,450,449 in later years. Four times the first year equals Spotrac's bonus exactly, and Over the Cap's own earned figure for Williams ($15,620,620) equals Spotrac's bonus plus $840,000. The gap is therefore at least partly caused by how this column was built.
* **Contract total difference.** One player, T.J. Sanders, has totals $75,000 apart ($10,720,408 on Spotrac, $10,645,408 on Over the Cap). Both sites list a $75,000 workout bonus in 2028, but Spotrac's 2028 base salary ($2,291,646) is $75,000 higher than Over the Cap's ($2,216,646), so the bonus appears to be counted twice. I could not confirm this against the contract itself.
* **Guarantee differences.** Five players have guaranteed amounts that differ by more than $100, and I do not know which site is closer to the contract documents. I did not have access to the contracts themselves.
* **Collection by script.** I read values from page data and page text by script. A page layout change would break the parsing, and the cache is the record of what was read.

## Reuse

The compiled table, scripts and notebook are released under the group repository license. The values themselves come from On3, Spotrac, Over the Cap and Wikipedia, which keep their own terms. Anyone reusing the data should credit those sources and check their terms before redistributing the underlying pages. I did not review each site's terms of use in detail.

## Scholarly context

* Penrose (2023) argues that a fair market value for NIL may be impossible to establish because it depends on what the market will pay, which is why I treat the On3 figure as one company's estimate.
* Gitelman (2013) and D'Ignazio and Klein (2020) argue that data is never raw and that numbers need their context and labor shown. That shapes the field notes and the cache.
* Jones (2020) tested two college athletics finance databases against Benford's Law, which asks whether a whole dataset looks plausible. That is different from checking a particular number, which is why my checks compare records against sources instead of only summarizing them.

Full references are at the end of `data-essay.qmd`.
