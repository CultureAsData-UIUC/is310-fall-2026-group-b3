# Audit of Knight-Newhouse athletics finance

Knight-Newhouse extracts financial figures from public NCAA Membership Financial Reporting System (MFRS) filings. Its funding categories can combine multiple NCAA lines. EADA, collected by the U.S. Department of Education, organizes financial disclosures around teams and institutional totals. Shared school names and fiscal labels allow rows to be paired. Matching labels or dollar values alone do not establish the same accounting scope. [Knight methodology](https://knightnewhousedata.org/about-the-data) | [Federal EADA tool](https://ope.ed.gov/athletics/)

## Illinois: a revenue gap and a missing profile chart

EADA covers July 1, 2024 through June 30, 2025. Its summary assigns $129,979,222 to teams (line 12) and leaves $44,632,959 unallocated (line 13), totaling $174,612,181. Illinois's preliminary EADA disclosure shows the two team components ($125,262,228 and $4,716,994) and $87,939,659 in football revenue. Its team table does not verify the full department total independently. [University EADA disclosure, p. 1](https://fightingillini.com/documents/download/2025/10/16/FY25_EADA_Report_-_Prelim.pdf#page=1)

The university's revised NCAA filing gives $130,490,376 across the sports columns and $64,270,802 as non-program-specific revenue. They total $194,761,178, exactly the Knight historical figure. Of the $20,148,997 gap, $19,637,843 falls between the two unassigned amounts. That locates the difference in the forms without determining which transactions account for it. The filing also reports $87,939,659 in football revenue. Its agreement with EADA demonstrates why the blank Knight profile cell is a display limitation. [NCAA filing, p. 92](https://fightingillini.com/documents/download/2026/1/29/FY25_IL_NCAA_Full_Report__Revised_1-22-26_.pdf#page=92)

Illinois's eight Knight revenue slices total $194,903,624. Subtracting the $142,446 transfer on line 5 of the revised NCAA filing gives the historical total exactly. This reconciliation is within Knight's two presentations of Illinois. It cannot explain the separate EADA gap. Four other profiles have differences between their category sums and their historical values, with no cause assigned here. [NCAA filing, p. 21](https://fightingillini.com/documents/download/2026/1/29/FY25_IL_NCAA_Full_Report__Revised_1-22-26_.pdf#page=21)

## Penn State: expenses and a reporting exclusion

Penn State's NCAA filing for the year ending June 30, 2025 reports $89,186,987 in football expenses and $254,643,919 in department expenses. Both match Knight. EADA reports $77,386,097 and $231,709,762. The EADA note says the department total excludes $22,934,838 in debt service, within $681 of the $22,934,157 department gap. NCAA line 34 combines debt service with leases and rental fees at $24,204,901. Applying that full line as an adjustment would overstate the EADA exclusion. The note leaves the $11,800,890 football gap unresolved. The football revenue in the NCAA report differs from EADA by $3,534,738 and does not appear in the Knight profile. [School report index](https://gopsusports.com/financial-reports) | [NCAA filing, pp. 65 and 103](https://storage.googleapis.com/gopsusports-prod/2026/02/05/IW8b4ZXbrdkZIDoc9OFKuwsOMrNWoYNqwPs8w3Gl.pdf#page=65) | [EADA snapshot](source_cache/eada_214777.json)

## Purdue and Michigan State: what exact ties can tell us

Purdue's $150,536,320 in department revenue and $37,193,229 in football expenses match exactly for EADA and Knight, while department expenses differ by $14,510,428. This is a profile-to-EADA observation. It does not establish why two measures match or prove identical treatment of expenses. [Purdue EADA snapshot](source_cache/eada_243780.json) | [Purdue Knight profile](https://knightnewhousedata.org/fbs/big-ten/purdue-university)

Michigan State reports identical EADA department revenue and expenses of $160,697,176. Its team-revenue caveat describes using reserves and adding sport losses back as revenue for reporting purposes. This supports an interpretation for Michigan State only. The note does not reconcile Knight's $179,891,651 revenue figure. [Michigan State EADA snapshot](source_cache/eada_171100.json)

## Northwestern and USC: institutional and period coverage

Their saved Knight profiles display academic spending but no athletics finance charts. EADA reports department revenues of $131,779,238 for Northwestern and $234,029,848 for USC. The underlying private-school NCAA figures were not retrieved. Knight's public-records methodology helps explain its limited coverage, but the profiles do not tell us whether either school refused a particular request. Northwestern reports September 2024 through August 2025. USC reports July 2024 through June 2025. USC's historical Knight path contains pac-12, while this dataset follows the 2024-25 Big Ten cohort. [Northwestern snapshot](source_cache/knight_147767.json) | [USC snapshot](source_cache/knight_123961.json)

## Judgment and evidence

| Decision | Rule |
|---|---|
| Comparable for transcription | A Knight amount and a same-school NCAA filing line cover the same measure and period. See the document rows marked same_filing_measure. |
| Comparable with caution | Both interfaces publish a value for the broad measure. Periods and definitions can differ. |
| Not comparable | A chart or matching category is absent. An NCAA amount found elsewhere stays in the filing audit with its own provenance. |

The [filing ledger](filing_checks.csv) records 12 document-to-field checks. Nine match, two report amounts absent from the profile and one cross-system number differs. Some printed amounts are compared against both systems for different purposes. The original 144 cache comparisons test extraction and reproduction. The institutional documents establish separately whether particular fields can be traced to school disclosures.
