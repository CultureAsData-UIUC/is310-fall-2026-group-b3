# Audit: On3 NIL valuations and the agreement between Spotrac and Over the Cap

This is my write-up for the audited dataset. The evidence is in `data/source_checks.csv`, `code/validation_output.txt` and `notebooks/valuation_to_contract_audit.ipynb`. It follows the five layers the course asks for. I read all pages on December 11, 2026, for the first 50 picks of the 2025 NFL Draft.

## What was audited, and how it connects to the created dataset

I audited two things. First, the On3 NIL valuation: what it claims to measure, how current it is, and where it is missing. Second, the contract figures that Spotrac and Over the Cap each publish for the same rookie contracts. The created dataset puts all of these next to each other, one row per player. They connect through one shared question: when three sites put a dollar figure next to the same player, what is each figure claiming?

## 1. Provenance

**On3.** On3 is a sports media company. Its methodology page (https://www.on3.com/nil/news/about-on3-nil-valuation-per-post-value/) says the valuation was a proprietary algorithm before July 1, 2026, and since then is a deal based model meant to reflect current player contract value. The page does not list the algorithm's inputs, does not say what happens to valuations made under the old model, does not define the status labels Final, Normal, Private and Pending, and does not say how often values update. It says athletes without a listed valuation lack enough information for one yet. Older On3 articles describe a base built from social media following, with adjustments for performance and exposure, but those are separate pages from different years, and I did not use them to describe the current model.

**Spotrac and Over the Cap.** Both are commercial sites that track NFL contracts. On the player pages I read, I did not find a statement of where their contract figures come from, so I cannot say whether they rely on the same reporting. That matters, because agreement between two sites that share a source would be weaker evidence than it looks.

**Wikipedia.** I took the pick order and college from the Wikipedia table for the 2025 draft and checked it for a continuous run of picks 1 to 100.

**Historical access.** Milestone 1 feedback asked whether historical On3 valuations stay reachable once players leave college. They do: all 50 players' profile pages still show a valuation or a status, last updated between December 2024 and February 2025.

## 2. Structure

* The same idea carries different labels. Spotrac calls the contract total "Base Cash Value" and shows guarantees as "Full Guarantee" and "Total Guarantee". Over the Cap shows the total, guaranteed amount and cash earned in a Contract History table, and shows the signing bonus only as yearly prorated amounts. The full mapping is in `data/field_dictionary.csv`.
* Names are spelled differently: Cam and Cameron Ward, Tetairoa and Tet McMillan, Tyleik and Tyliek Williams, Terrance and Terrence Ferguson, and T. J. against T.J. Sanders. I confirmed identity by draft position, which Over the Cap's contract history states, and by matching On3 profile addresses to names.
* On3 has two places a value can appear, the player's profile and the 2025 draft page. They do not always agree.
* Spotrac's "Career Earnings" header figure is a different quantity from Over the Cap's "Earned" figure, even though both sound like money received.

## 3. Transformation

1. I copied the draft table into a CSV (pick, player, position, college).
2. For each player, I ran a script that read the data each page loads (On3) or the text of the contract panel (Spotrac) or contract tables (Over the Cap) and saved the raw result in `data/source_cache/`.
3. My script `code/build_dataset.py` joined the three sources on pick, kept blanks as blanks, converted On3's timestamp to a date, summed Over the Cap's yearly bonus rows, and computed Spotrac minus Over the Cap.
4. My script `code/check_dataset.py` re-read the raw files and compared them with the CSV.

Problems found in my own transformations: ranking numbers such as "#11" were first read as dollar amounts and were fixed by requiring comma formatted dollar amounts; two Over the Cap players were missed because a team name contains digits and one name was written "J.T." instead of "JT"; and the Spotrac earnings field was first described as earned to date, which was wrong.

## 4. Coverage

* **Contract figures:** 50 of 50 players found on both Spotrac and Over the Cap.
* **On3 profile valuation:** 38 of 50 have a value and 12 are blank. By status label: 1 Final, 3 Normal, 44 Private, 2 Pending. The two Pending profiles show no valuation and no update date. For 10 Private profiles no valuation is shown.
* **On3 draft page:** collected for picks 1 to 32 only. For 4 of those 32 (Tyler Warren, Shemar Stewart, Donovan Jackson, Tyleik Williams) the draft page shows a value while the profile shows none. For Grey Zabel neither shows one.
* **Age of the On3 values:** the draft began on April 24, 2025. The valuations were last updated 70 to 142 days earlier (median 98), so none was updated around the draft, and none was updated after On3 changed its model in July 2026.
* **Cohort:** the first 50 picks. This is not a sample of the draft, and says nothing about later rounds or undrafted players.

## 5. Interpretation

**Claims the evidence supports**

* Spotrac and Over the Cap agree on the contract total within $100 for 49 of 50 players, on the signing bonus for 48 of 50, and on fully guaranteed money for 45 of 50.
* Where they disagree, the gaps are specific and checkable: T.J. Sanders' total differs by $75,000. Both sites list a $75,000 workout bonus in 2028, but Spotrac's 2028 base salary is also $75,000 higher, so the bonus appears to be counted twice. Alfred Collins' guarantee differs by $741,027, and the sites guarantee different amounts of 2028 salary ($269,458 on Spotrac, $1,010,470 on Over the Cap), which explains $741,012 of it. Mykel Williams' signing bonus differs by $734,118 while the totals match. Over the Cap's yearly bonus amounts are $3,695,155 in the first year and $3,450,449 in later years, which sum to less than Spotrac's bonus. Four times the first year equals Spotrac's figure exactly, and Over the Cap's own earned figure for Williams ($15,620,620) equals Spotrac's bonus plus $840,000. The gap is therefore at least partly caused by how my Over the Cap bonus column was built.
* Rookie contract totals fall steadily with draft pick (rank correlation of exactly -1.0). On3 valuations do not (-0.67), and their rank correlation with follower counts is 0.26 for the 38 players with both.
* On3's valuations are present for most but not all of the cohort and are months old relative to the draft.

**Claims that go beyond the evidence**

* Which site is right when they disagree. I did not have the contracts.
* Whether an On3 valuation predicts, or should match, any contract. They measure different things, and the contract total is largely set by slot.
* What the labels Final and Private mean, or why 12 profiles are blank. On3 does not say.
* That the valuation measures an athlete's worth. On3's own page says it is not a projection of marketing value.
* Any claim about causes, for example that followers drive valuation. The correlation is weak and there are 38 data points.
* Anything about players beyond the first 50 picks.
