# How much revenue did Illinois athletics report?

Brayden Levinson | IS310, Group B3 | December 2026

Illinois athletics reported $174.6 million in one public system and $194.8 million in another for 2024-25. A fan comparing athletic departments could reasonably expect one answer to the question in the title. A student trying to explain where the money came from needs to decide which report to open. The federal Equity in Athletics Disclosure Act (EADA) survey organizes much of its financial information around teams. The Knight-Newhouse College Athletics Database draws its financial figures from NCAA filings and groups incoming money by sources such as tickets, donations and conference distributions. The same institution becomes visible in different ways on these forms.

This project asks which comparisons survive a closer look at the records. Its original proposal included the Big Ten Conference's tax return. The final sample covers individual schools. A distribution can appear as money leaving the conference and entering a school. Adding those amounts would count activity at two levels without tracing the transactions between them. Keeping the schools as the unit of observation makes it possible to follow a number back to the report that produced it.

## Turning public reports into records

The custom dataset covers the 18 institutions in the Big Ten in 2024-25. The first step preserved working copies of two kinds of material. The EADA snapshots contain the institution's identifying information, reporting dates and financial screens. The Knight snapshots preserve the school profile and the exact numbers embedded behind its charts. The federal institution link can move on to the next annual survey, and a later visitor might find a different figure at the same address. The web interfaces also round some visible numbers to millions, which would erase small differences before the comparison began.

The second step defined the rows. One row describes a school, reporting period and measure. The initial 72 rows covered department and football revenue and expenses. Each source keeps its own amount. Python reads the named EADA row and selects the institution's own Knight series for fiscal year 2025. A conference median on the same chart would describe a different population. The final 108 rows add two EADA measures per school, revenue assigned to teams and revenue left unallocated. A separate audit table preserves eight funding categories for each of the 16 Knight profiles that display them.

Ohio State exposed a problem with an apparently simple rule. Its federal team screen contains a men's and women's subtotal of $255,084,856. It also contains a broader subtotal of $256,471,579 that includes coed teams. Selecting the first subtotal would leave out $1,386,723 and break the link to the department summary. The final procedure chooses the inclusive subtotal when the school reports one and checks it against summary line 12. Across all 18 schools, the two components add to the published EADA grand total.

## Following the Illinois difference

| FY2025 Illinois revenue | EADA | University NCAA filing |
|---|---:|---:|
| Assigned to teams or named sports | $129,979,222 | $130,490,376 |
| Unallocated or non-program-specific | $44,632,959 | $64,270,802 |
| Department total | $174,612,181 | $194,761,178 |

The columns preserve the forms' different allocation language. The NCAA subtotal adds the four sports columns on page 92. The total matches Knight's historical chart. Illinois's preliminary EADA disclosure also gives the men's and women's team-revenue figures that add to the federal team subtotal. Those checks provide independent school documentation for selected values in both columns. The records still leave an open question about which transactions the school assigned differently. [University EADA disclosure, p. 1](https://fightingillini.com/documents/download/2025/10/16/FY25_EADA_Report_-_Prelim.pdf#page=1) | [Revised NCAA filing, p. 92](https://fightingillini.com/documents/download/2026/1/29/FY25_IL_NCAA_Full_Report__Revised_1-22-26_.pdf#page=92)

Of the $20,148,997 gap, $19,637,843 falls between the two unassigned amounts. The corresponding team subtotals differ by $511,154. That arithmetic narrows the next question to department-wide entries. It cannot identify which donor, contract or accounting adjustment produced the gap. Football makes the danger of guessing clear. Illinois reports $87,939,659 in football revenue in both its EADA materials and NCAA filing. The Knight profile has no football revenue chart. Entering zero would turn a publishing decision into a false financial claim.

A different discrepancy appears inside Knight's Illinois profile. Adding the eight displayed revenue categories produces $194,903,624, or $142,446 more than its historical revenue total. Illinois's NCAA filing lists a negative transfer back to the university for exactly $142,446. Subtracting that amount reconciles the displays. Five of the 16 available profiles have slice sums that differ from their historical totals. Applying the Illinois explanation to the other four schools would go beyond the evidence. [Revised NCAA filing, p. 21](https://fightingillini.com/documents/download/2026/1/29/FY25_IL_NCAA_Full_Report__Revised_1-22-26_.pdf#page=21)

## When agreement and disagreement change meaning

Purdue provides a reason to keep expenses in a revenue project. Its two department revenue values match to the dollar, as do its football expense figures. Yet the department expense totals differ by more than $14.5 million. Lawrence, Gabriel and Tuttle (2010) explain how cost allocation can vary across athletics departments. Their analysis frames a question a researcher can take back to the school: which shared costs were assigned to a sport, and which remained at department level? A match in football cannot answer that question for the whole institution.

Penn State supplies a more specific lead. Its two department expense totals differ by $22,934,157. The school's EADA note says it excluded $22,934,838 in debt service. The amounts are $681 apart. NCAA line 34 combines debt service with leases and rental fees and reports $24,204,901. Using that full line as an adjustment would create another mismatch. The note makes debt service worth investigating without closing the reconciliation. The NCAA filing also confirms Knight's football expense figure of $89,186,987. The EADA football figure is $11,800,890 lower, and the department note does not explain how that difference breaks down by sport. [Penn State filing](https://gopsusports.com/financial-reports)

Eight schools report identical department revenue and expenses in EADA. None of the 16 populated Knight pairs do. Matheson, O'Connor and Herberger (2012) show how the treatment of institutional support changes conclusions about athletic profitability. Michigan State provides an example from a particular school. Its EADA explanation describes using reserves and adding sport losses back as revenue for reporting purposes. The other seven equal pairs cannot establish that each school used the same adjustment. Jones (2020) found that five years of EADA and USA Today data largely followed the expected first-digit distribution. His result illustrates a difference in scale. A broad statistical test cannot settle whether one school's categories match. [Michigan State EADA record](source_cache/eada_171100.json)

## What the blanks preserve

Northwestern and USC remain in the dataset even though their selected Knight profiles show academic spending only. EADA records $131,779,238 in department revenue for Northwestern and $234,029,848 for USC. Removing those institutions would silently change the population behind a statement about the Big Ten. Knight's methodology describes public-record access limits for institutions that do not share athletics financial reports. The profiles document what a visitor could see and do not establish that either university refused a particular request. Northwestern also reported September through August, two months later at each end than the July-through-June period used by the other 17 schools. [Knight methodology](https://knightnewhousedata.org/about-the-data)

Penn State's Knight revenue chart reports zero dollars for student fees. That is an observed value in a named category. Northwestern has no corresponding chart, so it contributes no category rows. Illinois has a chart but it offers no direct counterpart to EADA's unallocated revenue line. A ticket dollar can be assigned to a team or held at department level. A table organized by who paid cannot answer how the school allocated receipts unless the source records both facts.

## What can be claimed

The 144 initial cache checks show that the collector reproduces its saved inputs. The school reports answer whether a displayed figure can be traced to a particular filing. Finding the Illinois football figure changed what the audit records about missingness. The absence is located at the profile, while the source figure has its own place in the filing ledger. The Ohio State subtotal changed the extraction rule. The original code could reproduce its figures even though the first attempt to add a new measure made an assumption about which team subtotal to use.

The strongest conclusion about Illinois is that most of its cross-system revenue gap sits in the unassigned amounts. Penn State identified a large exclusion, and the available categories still leave a residual. Both findings depend on keeping source labels, notes and blank records alongside the numbers. A ranking made from a single revenue column would lose the evidence needed to explain what was being ranked.

## Reproducibility and reuse

[Final custom dataset](big_ten_finance_final.csv) | [Revenue-source audit](knight_revenue_sources.csv) | [Filing checks](filing_checks.csv) | [Notebook](finance_analysis.ipynb) | [Builder](build_final.py) | [Reuse guide](README.md) | [AI assistance](ai-chat-log.md)

Suggested citation: Levinson, B. (2026). *How much revenue did Illinois athletics report?* IS310 Group B3. Cite the version used for analysis.

## Works cited

Jones, W. A. (2020). A Benford analysis of National Collegiate Athletic Association Division I finance data. *Journal of Sports Economics, 21*(3), 234-255. [DOI](https://doi.org/10.1177/1527002519887430)

Lawrence, H. J., Gabriel, E. A., & Tuttle, L. E. (2010). Using activity-based costing to create transparency and consistency in accounting for Division I intercollegiate athletics. *Journal of Intercollegiate Sport, 3*(2), 366-381. [DOI](https://doi.org/10.1123/jis.3.2.366)

Matheson, V. A., O'Connor, D. J., & Herberger, J. H. (2012). The bottom line: Accounting for revenues and expenditures in intercollegiate athletics. *International Journal of Sport Finance, 7*(1), 30-45. [DOI](https://doi.org/10.1177/155862351200700103)

Knight-Newhouse College Athletics Database. (n.d.). *About the data*. [Methodology](https://knightnewhousedata.org/about-the-data)

U.S. Department of Education. (n.d.). *Equity in Athletics Disclosure Act*. [Data tool](https://ope.ed.gov/athletics/)

University of Illinois Division of Intercollegiate Athletics. (2025, 2026). *FY2025 preliminary EADA disclosure* and *FY2025 NCAA financial report, revised January 22*. [School disclosure](https://fightingillini.com/documents/download/2025/10/16/FY25_EADA_Report_-_Prelim.pdf) | [NCAA filing](https://fightingillini.com/documents/download/2026/1/29/FY25_IL_NCAA_Full_Report__Revised_1-22-26_.pdf)

Pennsylvania State University. (2026). *FY2025 NCAA Membership Financial Reporting System report*. [School reports](https://gopsusports.com/financial-reports)
