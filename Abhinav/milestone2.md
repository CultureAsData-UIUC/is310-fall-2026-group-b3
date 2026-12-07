# Milestone 2: Big Ten athletic spending

For our group project, I'm looking at how Big Ten schools spend money on athletics. At first I mostly wanted to compare schools and see who spent more. Once I started looking through the reports, I realized the categories were just as important as the amounts. A big spending number doesn't always explain where the money went.

My main question is: **What do the spending categories tell us about college athletics, and what do they leave out?**

## What I collected

My main dataset is `athletic_spending.csv`. It has 122 records. The records cover different parts of athletic spending, so I added an `analysis_subset` column to keep the comparisons separate.

| Part of the dataset | Records | Why I picked it |
|---|---:|---|
| `department_categories` | 24 | I compared the same 12 expense categories for Illinois and Purdue in 2024. I started with Illinois because I go here, and I wanted another Big Ten school to compare with it. |
| `football_total` | 26 | I used the 13 schools in the 2023 and 2024 Knight-Newhouse football spending table I had started with. Using the same schools for both years makes the comparison easier to follow. |
| `football_coaching_compensation` | 36 | I picked six schools that were Big Ten members throughout 2020–2025. I wanted to look at the same spending category over several years without starting with every school in the conference. |
| `department_expense_totals_2025` | 36 | I added the 2025 athletics expense totals from EADA and Knight-Newhouse for all 18 Big Ten schools, using our group's shared dataset. |

Each row has a school, a fiscal year, a spending figure and a source. Some of the totals include expenses shown in other rows. For example, football coaching salaries are already part of larger coaching and department totals. I can't add the different groups together and call that total Big Ten spending.

I kept EADA and Knight-Newhouse as separate sources too. They don't use exactly the same reporting rules. I also left NIL estimates out of this dataset. An estimated NIL value isn't the same thing as a school reporting money it spent.

## Why I used different schools

For the football spending comparison, I used Illinois, Indiana, Iowa, Maryland, Michigan, Michigan State, Minnesota, Nebraska, Ohio State, Penn State, Purdue, Rutgers and Wisconsin. The other five current Big Ten schools aren't in this sample. I didn't want to mix figures from different tables and act like I had one complete conference dataset. Missing from my sample doesn't mean a school spent nothing.

For the coaching comparison, I used Illinois, Iowa, Michigan, Michigan State, Ohio State and Purdue. All six belonged to the conference during the years I studied. I chose a smaller group so I could compare the same schools from 2020 through 2025 and check the numbers individually. This is a sample, not a history of coaching spending for every Big Ten school.

I checked membership against the [Big Ten's official history](https://bigten.org/news/2025/8/29/2025-8-29-blog-big-ten-expansion-timeline-and-history-37958.aspx) and its [2024 expansion announcement](https://bigten.org/wvb/article/blt257197176c07308f/). The conference had 14 schools during FY2020 through FY2024. Oregon, UCLA, USC and Washington joined on August 2, 2024, during FY2025, bringing the number to 18. I added the year-by-year membership check to my Python script. All 122 rows belong to schools that were in the Big Ten for the fiscal year shown.

That doesn't make every subset a complete conference sample. In the 2023 and 2024 football spending group, I have 13 of the 14 members from those years. Northwestern is the one left out, since the public Knight-Newhouse financial data didn't give me the same coverage. My six-school coaching group is a selection of long-time members, so the other schools were left out by choice. The 2024 department category comparison only uses Illinois and Purdue. The four new members aren't part of those older samples because they hadn't joined yet. In FY2025, I included all 18 members in the EADA versus Knight-Newhouse comparison, even where a source doesn't show a figure. This helps me keep missing data separate from schools that weren't in my sample.

There are gaps in the source data as well. EADA has a 2025 expense amount for all 18 schools. In the Knight-Newhouse profiles I used, Northwestern and USC don't have a 2025 department expense amount. Both are private schools, where public access to financial records is different. I left those cells blank instead of entering zero. I haven't checked whether those exact amounts are available somewhere else.

Some reporting periods still need care. Northwestern's EADA period differs from most other schools. For Illinois in FY2025, EADA covers July 1, 2024 through June 30, 2025, and I found an original NCAA statement for the year ended June 30, 2025. Those two Illinois records have the same year-end, although their reporting rules are different. I wouldn't assume the dates line up for every other school without checking its report. I used [EADA](https://ope.ed.gov/athletics/) and [Knight-Newhouse's data notes](https://knightnewhousedata.org/about-the-data) to understand the sources.

## What came from the reports and what I added

I kept the reported amounts, category names and source links in the CSV. I also added columns where I explain what I think a category includes or leaves out. Those explanations are my interpretation, not something a university reported as a fact.

| From the reports | My notes or additions |
|---|---|
| `school`, `fiscal_year`, `source`, `category`, `amount_usd`, `share_pct`, `value_status`, `period_start`, `period_end`, `source_url` | `payer_actor`, `recipient_or_beneficiary`, `interpretation`, `financial_relationship`, `interpretive_limit` |
| `ncaa_report_lines` is based on Knight-Newhouse's explanation of the NCAA reporting lines | `analysis_subset` keeps the different comparisons separate. `source_checks.csv` records what I checked |

A good example is coaching pay. NCAA line 23 includes certain third-party payments guaranteed by a university. Because of that, I noted that a coaching total might include more than money paid directly by the school. That doesn't mean every school had a third-party payment. In Illinois's 2024 report, the amount on that line was zero.

Two categories were especially hard to understand from the headline numbers:

- **Facilities, Debt Service, and Equipment:** This includes equipment, building-related debt, leases and overhead. The total doesn't identify the specific buildings, contracts or companies involved.
- **Coaches Compensation:** This includes pay and benefits for coaches, along with certain other payments. The total doesn't tell me what each coach received.

I also looked at **Competition Guarantees - Expenses**. The annual total doesn't tell me which games the payments were for. Chenglin's data looks at individual guarantee games, so we'd need to match specific records before treating the two sources as evidence of the same payments.

## Checking Illinois's original NCAA report

I used the [Illinois FY2024 NCAA financial report](https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/fightingillini.com/documents/2025/1/23/UIUC_NCAA_Report_Final_1.15.25.pdf) to look more closely at the 2024 numbers in my dataset.

Knight-Newhouse reports **$47,667,874** for Illinois under facilities, debt service and equipment. The NCAA report breaks that number into four lines:

| NCAA line | Expense | Amount | PDF page |
|---|---|---:|---|
| 29 | Sports equipment, uniforms and supplies | $3,072,913 | [49](https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/fightingillini.com/documents/2025/1/23/UIUC_NCAA_Report_Final_1.15.25.pdf#page=49) |
| 34 | Facilities debt service, leases and rental fees | $19,985,106 | [54](https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/fightingillini.com/documents/2025/1/23/UIUC_NCAA_Report_Final_1.15.25.pdf#page=54) |
| 35 | Direct overhead and administrative expenses | $24,609,855 | [55](https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/fightingillini.com/documents/2025/1/23/UIUC_NCAA_Report_Final_1.15.25.pdf#page=55) |
| 36 | Indirect institutional support | $0 | [56](https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/fightingillini.com/documents/2025/1/23/UIUC_NCAA_Report_Final_1.15.25.pdf#page=56) |
| | **Total** | **$47,667,874** | |

These amounts add up exactly to the Knight-Newhouse total. What surprised me was the overhead amount. When I first saw the word "facilities," I expected more of the money to be for buildings or equipment. The original report showed a different mix.

I also checked Illinois's coaching total. NCAA line 22 shows **$34,593,992** for coaching salaries, benefits and bonuses. Lines 23 and 41A are both **$0**, so the department coaching total matches Knight-Newhouse's **$34,593,992**. The football coaching amount on line 22 is **$15,136,621**, which also matches my 2024 football coaching figure. [Illinois NCAA report, expense summary](https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/fightingillini.com/documents/2025/1/23/UIUC_NCAA_Report_Final_1.15.25.pdf#page=80).

These are useful checks, but the totals still don't tell me who received each payment or which contracts were involved. I used Python to add up the saved line amounts and check them against the CSV.

## What I found for Purdue

I wanted to check Purdue too, since it's the other school in my 2024 category comparison. Knight-Newhouse reports **$30,025,623** for Purdue's facilities, debt service and equipment and **$23,298,385** for coaching compensation.

Purdue's [FY2024 university financial report](https://www.purdue.edu/treasurer/finance/wp-content/uploads/2024/12/508_FY2024-Purdue-Financial-Report-BLENDED-FINAL-10_25_24.pdf) covers the entire university, not the same NCAA athletics expense categories. I didn't use those university-wide totals to check the athletics numbers.

Instead, I used the FY2024 NCAA report-line figures published in the [Extra Points Library](https://library.extrapointsmb.com/view/6663). Those lines add up to **$131,292,067** in total expenses, matching the total of Purdue's 12 categories in my CSV.

Here's the facilities breakdown for both schools:

| NCAA line | Expense | Illinois | Purdue |
|---|---|---:|---:|
| 29 | Sports equipment, uniforms and supplies | $3,072,913 | $2,520,928 |
| 34 | Facilities debt service, leases and rental fees | $19,985,106 | $14,525,464 |
| 35 | Direct overhead and administrative expenses | $24,609,855 | $12,979,231 |
| 36 | Indirect institutional support | $0 | $0 |
| | **Knight-Newhouse category total** | **$47,667,874** | **$30,025,623** |

The biggest difference is in overhead, where Illinois reports about $11.6 million more than Purdue. That's something I wouldn't have noticed if I only compared the larger category totals.

Purdue's coaching compensation shows a difference within the category too. The reported lines include **$23,161,768** on line 22 and **$136,617** on line 23, which covers certain third-party compensation. Together, they match the **$23,298,385** Knight-Newhouse total. Illinois reported zero on line 23. This helps explain why two coaching totals don't always represent the same types of payments.

I compared the saved line figures with all 12 Purdue categories using Python, and all 12 matched. I found one more way to check the numbers: the *Journal & Courier* reported on Purdue's 2023–24 NCAA financial report after obtaining it through a public records request. The paper gave about $14.5 million for facilities debt service and almost $13 million for direct overhead. Those figures are consistent with the more precise numbers on lines 34 and 35 above. [Journal & Courier report, via Yahoo](https://sports.yahoo.com/article/paying-players-private-equity-roster-083056870.html).

I still haven't found a freely accessible copy of the full Purdue NCAA athletics report. The [Extra Points document listing](https://library.extrapointsmb.com/schools/234/purdue-university) identifies it as **23-24 NCAA Rev and Exp report.pdf**, but the full document isn't freely available from that listing. The university-wide financial report isn't a substitute. So my Purdue checks cover all 12 categories using a secondary source, with two major expense lines backed up by the reporting above. They aren't a line-by-line verification against Purdue's original PDF.

## How Knight-Newhouse groups the expenses

Knight-Newhouse starts with figures reported through the NCAA's financial reporting system. It groups several NCAA lines into broader categories for its website. I used its [methodology page](https://knightnewhousedata.org/about-the-data) to note which lines are included in the 2024 categories.

| Knight-Newhouse category (FY2024) | NCAA lines |
|---|---|
| Athletic Student Aid | 20 |
| Competition Guarantees - Expenses | 21 |
| Coaches Compensation | 22, 23, 41A |
| Non-Coaching Athletics Staff Compensation | 24, 25 |
| Total Coaching Severance | 26 |
| Recruiting | 27 |
| Game Expenses and Travel | 28, 30, 41 |
| Facilities, Debt Service, and Equipment | 29, 34, 35, 36 |
| Medical | 37 |
| Other Expenses | 31, 32, 33, 38, 40 |
| Student-Athlete Meals (Non-Travel) | 39 |
| Excess Transfers Back | Listed separately from the regular expense lines |

The facilities comparison is one example of why this matters. Debt payments, equipment and overhead are all grouped together. Coaching compensation also combines different kinds of payments. And **Other Expenses** includes several unrelated costs. In 2024, Purdue reported around **$15.6 million** in that category and Illinois around **$15.2 million**, but I can't identify every expense behind those totals from my CSV.

The categories changed in FY2025 as well. Knight-Newhouse notes changes to athletic aid and meals, a separate facilities maintenance line (35A) and a new revenue-sharing line (44). I wouldn't compare a 2024 category with a similarly named 2025 category without checking what changed first.

## Illinois: EADA versus Knight-Newhouse in 2025

I also compared the Illinois department expense totals in our group's shared dataset. The two sources give different numbers for FY2025:

| Source | FY2025 reported athletics expenses |
|---|---:|
| EADA | $174,612,181 |
| Knight-Newhouse | $189,859,538 |
| **Difference** | **$15,247,357** |

The EADA record covers July 1, 2024 through June 30, 2025. I found the [original Illinois FY2025 NCAA statement](https://fightingillini.com/documents/download/2026/2/13/FY25_AUP_-_Final_6_30_25.pdf#page=21), which is for the year ended June 30, 2025. Its total operating expenses are **$189,859,538**, an exact match to Knight-Newhouse. That confirms where the Knight-Newhouse total came from and rules out a mistaken transcription of that number. I also checked the $174,612,181 EADA amount against [the published FY2024–25 federal EADA data](https://collegeathleticsmoney.com/leaderboards/total-expenses/).

So the two figures cover a period with the same ending date, and both numbers have a traceable source. The $15.2 million difference is not just a math mistake. The [NCAA's reporting guidance](https://www.ncaa.org/what-we-do/finances/financial-reporting-system/) and [Knight-Newhouse methodology](https://knightnewhousedata.org/about-the-data) explain why NCAA expense categories use different rules from the federal EADA survey. The NCAA report also includes expenses that aren't all broken out the same way in EADA. I still can't divide this particular $15.2 million gap into exact causes without the underlying EADA expense accounts. I kept the difference as a finding rather than guessing an explanation.

The original NCAA statement also let me check two more Knight-Newhouse categories for 2025:

| FY2025 Illinois category | NCAA statement line amounts | Total shown by Knight-Newhouse |
|---|---|---:|
| Facilities, Debt Service, and Equipment | 29: $2,585,157; 34: $17,770,740; 35: $15,533,515; 35A: $7,954,285; 36: $0 | $43,843,697 |
| Coaches Compensation | 22: $35,517,131; 23: $0; 41A: $911,087; 42A: $697,275 | $37,125,493 |

Both sums match the figures on [Knight-Newhouse's Illinois profile](https://www.knightnewhousedata.org/fbs/big-ten/university-illinois-urbana-champaign) and the [original NCAA expense statement](https://fightingillini.com/documents/download/2026/2/13/FY25_AUP_-_Final_6_30_25.pdf#page=21). Line 35A, facilities maintenance and operations, is a new separate reporting line in FY2025. That gives me a real example of how the categories changed from one year to the next. A change in a category's total doesn't necessarily mean the school started or stopped spending money on the same thing.

I also noticed that Illinois reports the exact same total revenue and total expenses in EADA. Eight of the 18 schools are marked with that pattern in the group's saved 2025 data. I haven't independently checked the revenue totals in this spending-only dataset, so I'm treating this as something to look into rather than proof of any particular accounting practice.

## Comparing years and checking my data

The football coaching figures cover 2020 through 2025. I used the dollar amounts displayed by Knight-Newhouse with inflation adjustment turned off. That means a change between two years is a change in reported dollars, not necessarily an increase or decrease after inflation.

I also have 2023 and 2024 football spending totals for 13 schools. Purdue's 2024 value was N/A in the saved report table I started from, so my CSV only has 12 schools with a figure in both years. I left the original record blank rather than entering zero. I later found **$31,387,598** for Purdue's FY2024 football expenses on the [public Knight-Newhouse school profile](https://knightnewhousedata.org/fbs/big-ten/purdue-university). That means the N/A is a limitation of my original table, not evidence that Purdue's football expenses are unknown everywhere. I kept the starting sample unchanged so the saved transcription checks still agree with it, and I'm pointing out the newer source here.

Looking only at the 12 schools with amounts for both years, 11 reported higher football spending in 2024, while Wisconsin reported a lower amount. Indiana had the largest increase in my saved comparison, from **$34,163,990** to **$61,588,425**. I can't tell how much of those changes came from reporting definitions just by comparing the totals. In my separate six-school coaching series, five schools had a higher nominal amount in 2025 than in 2020, and one had a lower amount. Ohio State rose from **$18,058,007** to **$33,096,548**. Those comparisons stay within each group instead of adding unrelated totals together.

I ran `check_dataset.py` to look for missing amounts, repeated records, bad source links and differences between the saved comparisons and the main CSV. The script also checks category percentages, adds up the saved NCAA line amounts and calculates the Illinois EADA versus Knight-Newhouse difference.

My `source_checks.csv` records two kinds of checks:

- **50 public-table checks.** The saved amounts and percentages agree with my CSV. These are transcription checks, not verification of the original university financial reports.
- **36 football coaching salary checks.** I compared the six Knight-Newhouse school tables for 2020–2025 with the saved figures, using ChatGPT to help with the comparison. The inflation adjustment was turned off, and all 36 figures matched.

The script found no structural issues with the saved files. That doesn't mean every source figure is correct. The script works with data already saved in the folder and doesn't open the websites or pull new reports.

## What I couldn't fully check

There are a couple of limits to my audit that I want to be clear about. For Purdue, I compared all 12 of my 2024 spending categories with the NCAA expense-line figures published by Extra Points. They matched, and a newspaper article based on Purdue's original report also supports two of the larger figures. But I wasn't able to access Purdue's full NCAA athletics report myself. So I'm treating this as a check against published secondary data, not as a direct check of Purdue's original document.

I also found a **$15,247,357** difference between Illinois's 2025 expenses in EADA and Knight-Newhouse. I checked the Knight-Newhouse amount against Illinois's original NCAA statement and traced the EADA amount to the published federal data. The two systems use different reporting rules, but I don't have the detailed EADA expense accounts needed to identify exactly which categories make up the difference. I don't want to guess at the reason or claim one total is wrong.

I checked the Big Ten membership dates for all 122 rows in my dataset, but my earlier spending groups are still samples rather than complete conference totals. In the 2025 comparison, Knight-Newhouse doesn't show a department expense figure for Northwestern or USC in the profiles I used. I left those amounts missing instead of treating them as zero. These limits affect how far I can take the comparisons, but they don't change the figures I recorded or the checks I finished.

## Readings that helped me think about the data

Lawrence, Gabriel and Tuttle wrote about making athletics accounting more consistent and easier to understand. That connects to my project because the category names make a difference in how I compare schools. Jones looked at NCAA finance data using Benford analysis, which also reminded me that checking numbers matters. My Python checks are much simpler than that kind of analysis, but I still wanted to be clear about what they do and don't verify.

## What I learned

I thought I'd spend most of my time comparing dollar amounts. Looking at the original expense lines changed my approach. For example, Illinois's facilities number makes more sense once I see how much comes from debt and overhead. The same thing happens with coaching pay, where one total can include payments from different sources. I want my part of the group project to explain those differences, not just show which school has the bigger number.

## AI use

I used ChatGPT while organizing the dataset, updating the Python checks, finding sources, comparing saved figures and revising the writing. I kept links to the reports and explained which numbers I checked against an original document and which came from public tables or a secondary source. I also kept a short explanation in `ai-use-log.md`.

## Sources and readings

- [Illinois FY2024 NCAA financial report](https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/fightingillini.com/documents/2025/1/23/UIUC_NCAA_Report_Final_1.15.25.pdf)
- [Illinois FY2025 NCAA agreed-upon procedures statement, expense totals on PDF page 21](https://fightingillini.com/documents/download/2026/2/13/FY25_AUP_-_Final_6_30_25.pdf#page=21)
- [Purdue FY2024 university financial report](https://www.purdue.edu/treasurer/finance/wp-content/uploads/2024/12/508_FY2024-Purdue-Financial-Report-BLENDED-FINAL-10_25_24.pdf)
- Extra Points Library. [Purdue FY2024 NCAA financial report lines](https://library.extrapointsmb.com/view/6663). Accessed December 6, 2026.
- Baird, N. (2025, June 12). [Paying players, private equity, roster limits: What House settlement means for Purdue](https://sports.yahoo.com/article/paying-players-private-equity-roster-083056870.html). *Indianapolis Star*, via Yahoo Sports.
- [Knight-Newhouse, About the Data](https://knightnewhousedata.org/about-the-data)
- [Knight-Newhouse FAQ](https://knightnewhousedata.org/faq)
- [Knight-Newhouse 2024 expense report](https://knightnewhousedata.org/reports/58d7a6f8)
- [Knight-Newhouse 2023–2024 football report](https://knightnewhousedata.org/reports/3c45c499)
- [US Department of Education, EADA](https://ope.ed.gov/athletics/)
- [NCAA financial reporting FAQ](https://ncaaorg.s3.amazonaws.com/ncaa/finance/NCAAFIN_FAQs.pdf#page=2)
- [Big Ten membership announcement](https://bigten.org/wvb/article/blt257197176c07308f/)
- [Big Ten conference expansion history](https://bigten.org/news/2025/8/29/2025-8-29-blog-big-ten-expansion-timeline-and-history-37958.aspx)
- [Journal & Courier reporting on Purdue's original NCAA financial report](https://sports.yahoo.com/article/paying-players-private-equity-roster-083056870.html)
- [EADA FY2024–25 school expense listing](https://collegeathleticsmoney.com/leaderboards/total-expenses/)
- Lawrence, H. J., Gabriel, E. A., & Tuttle, L. E. (2010). *Using Activity-Based Costing to Create Transparency and Consistency in Accounting for Division I Intercollegiate Athletics.* Journal of Intercollegiate Sport, 3(2), 366–381. https://doi.org/10.1123/jis.3.2.366
- Jones, W. A. (2020). *A Benford Analysis of National Collegiate Athletic Association Division I Finance Data.* Journal of Sports Economics, 21(3), 234–255. https://doi.org/10.1177/1527002519887430
