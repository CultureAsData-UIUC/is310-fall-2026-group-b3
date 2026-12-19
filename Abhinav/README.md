# Big Ten Athletic Spending

Abhinav Penaganti | IS 310 | Group B3

## About My Project

For our group project on the business of college sports, I decided to look at athletic spending across the Big Ten. I've always been interested in college sports, and I wanted to better understand how much these schools spend and where all the money goes. Since I go to Illinois, I was especially interested in comparing our spending with other Big Ten schools.

At first, I thought I would mainly be comparing how much each school spent. As I started going through the financial reports, I realized I also needed to understand what was included in each spending category and how the schools reported their expenses.

## Project Files

- [Data Essay](data-essay.qmd): My final essay explaining my research, findings and what I learned throughout the project.
- [Athletic Spending Dataset](athletic_spending.csv): My final dataset containing 122 spending records.
- [Source Checks](source_checks.csv): The comparisons I made between my dataset and the saved source figures.
- [Report Lines](report_lines.csv): The individual financial report lines I used for some of my comparisons.
- [Jupyter Notebook](spending_analysis.ipynb): My calculations, data analysis and visualization.
- [Python Script](check_dataset.py): The code I used to check my dataset.
- [Validation Results](validation_output.txt): The results from running my Python script.
- [Milestone 2](milestone2.md): More detailed information about my sources, audit and earlier findings.
- [Instructor Feedback](instructor_feedback_milestone2.md): Feedback I received on my dataset during Milestone 2.
- [AI Use Log](ai-use-log.md): How I used ChatGPT throughout the project.

## Where I Got My Data

Most of my data came from the [Knight-Newhouse College Athletics Database](https://knightnewhousedata.org/). The database uses financial reports submitted by universities to the NCAA and organizes the expenses into different categories.

I also went through some of the original financial reports because I wanted to see what was included in the larger spending categories on Knight-Newhouse.

Some of the main sources I used were:

- [Knight-Newhouse 2024 athletic expenses](https://knightnewhousedata.org/reports/58d7a6f8)
- [Knight-Newhouse football spending comparison](https://knightnewhousedata.org/reports/3c45c499)
- [Knight-Newhouse methodology](https://knightnewhousedata.org/about-the-data)
- [Illinois 2024 NCAA financial report](https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/fightingillini.com/documents/2025/1/23/UIUC_NCAA_Report_Final_1.15.25.pdf)
- [Illinois 2025 NCAA financial report](https://fightingillini.com/documents/download/2026/2/13/FY25_AUP_-_Final_6_30_25.pdf)
- [Extra Points Library](https://library.extrapointsmb.com/view/6663)
- [Equity in Athletics Disclosure Act (EADA) database](https://ope.ed.gov/athletics/)
- [Our group's financial dataset](https://github.com/CultureAsData-UIUC/is310-fall-2026-group-b3/blob/main/Brayden/big_ten_finance_final.csv)

## How I Created My Dataset

I started by collecting the 2024 athletic spending figures for Illinois and Purdue from Knight-Newhouse. I wanted to compare two public Big Ten schools using the same spending categories. I then collected football spending figures from 2023 and 2024 and football coaching expenses from 2020 through 2025.

When I went through the Knight-Newhouse tables, I recorded the school names, spending categories, dollar amounts and source links. I then organized those figures into individual records, with each row representing one spending amount or missing entry for a particular school, year and source. I chose CSV because most of the information I collected followed the same structure, and I wanted to be able to work with the data in Python and share it with someone else without requiring specific spreadsheet software.

I organized the data into a CSV and kept the original category names, dollar amounts and source links. I gave each row its own record ID so I could match the numbers in my dataset with the numbers I was checking from the sources.

I originally had 86 records in my dataset. I later added 36 records from our group's financial dataset so I could compare the 2025 athletic department expenses reported by EADA and Knight-Newhouse.

Based on Professor LeBlanc's feedback, I added an `analysis_subset` column to separate the different parts of my dataset. I also updated the NCAA report line references for the coaching compensation records after going through Illinois's original financial reports.

Once I had everything together, I used Python to check for duplicate records, missing amounts, differences between my dataset and the saved source figures and whether each school was part of the Big Ten during the year listed.

## What's in My Dataset

My final dataset has 122 records covering 18 different Big Ten schools. I separated the records into four groups because I was looking at different types of spending.

| Group | Number of Records | What I Compared |
|---|---:|---|
| `department_categories` | 24 | 12 spending categories for Illinois and Purdue in 2024 |
| `football_total` | 26 | Football expenses for 13 schools in 2023 and 2024 |
| `football_coaching_compensation` | 36 | Coaching expenses for six schools from 2020 through 2025 |
| `department_expense_totals_2025` | 36 | EADA and Knight-Newhouse expenses for all 18 schools, including missing amounts |

Each row represents a spending category or total for a school, fiscal year and source.

I kept these groups separate because some of the expenses overlap. For example, football coaching expenses are already included in total football expenses. Adding everything in my dataset together would count some of the same money twice.

All dollar amounts are in US dollars and have not been adjusted for inflation.

## Dataset Columns

| Column | Description |
|---|---|
| `record_id` | A unique ID I assigned to each record |
| `school` | The university reporting the expenses |
| `fiscal_year` | The fiscal year of the reported amount |
| `category` | The spending category listed by the source |
| `amount_usd` | The reported amount in US dollars |
| `share_pct` | The percentage of department expenses when available |
| `source` | Where I collected the data from |
| `source_url` | A link to the source |
| `period_start` | The beginning of the reporting period, when available |
| `period_end` | The end of the reporting period, when available |
| `analysis_subset` | Which of my four comparisons the record belongs to |
| `value_status` | Whether the source provided a spending amount |
| `ncaa_report_lines` | The NCAA financial report lines associated with the category |
| `payer_actor` | Who I think is responsible for paying the expense |
| `recipient_or_beneficiary` | Who might receive or benefit from the money |
| `financial_relationship` | The type of financial relationship represented by the expense |
| `interpretation` | My explanation of what the spending category represents |
| `interpretive_limit` | What I wasn't able to determine from the reported amount |

## My Audit Data

I created two other CSV files while checking my spending dataset.

In [source_checks.csv](source_checks.csv), I kept the amounts and percentages I found in the Knight-Newhouse tables and charts. This file contains 86 records, including 50 public table checks and 36 football coaching compensation checks.

I used `record_id` to match each check with a row in my spending dataset. The `check_type` column shows which type of source I checked, and the `result` column shows whether the figures matched. I also kept the source links so someone else could go back and check the numbers.

In [report_lines.csv](report_lines.csv), I recorded 22 individual expense lines and totals from the financial reports and saved secondary sources I used. I included the school, fiscal year, report line, expense description, dollar amount and source. I also included the PDF page number when available.

The `scope` column is important because some expenses are reported for football specifically, while others are reported for the entire athletic department or without specifying a sport. I kept these separate so I wouldn't count the same expenses twice.

## Decisions I Made With My Data

One of the things I wanted to understand was who was paying the money and who was receiving it. This was harder to figure out than I originally expected because most of the reports only showed spending totals.

For example, I listed lenders as possible recipients of debt payments, but the financial reports didn't tell me which lenders received the money. The columns where I explain the payer, recipient and financial relationship are based on my understanding of the spending categories. They aren't directly reported by the universities.

I also originally wanted to include NIL estimates in my dataset, but I decided to leave them out. An athlete's estimated NIL value doesn't necessarily tell me how much money the athlete received or how much the university spent.

Another decision I made was to leave missing amounts blank instead of entering zero. I came across this problem when looking at Purdue's football spending in 2024. The original table listed N/A and showed a 100% decrease, but Purdue's individual page showed that the school spent over $31 million. I kept the original entry blank and looked at the amount from Purdue's page separately.

I also kept the EADA and Knight-Newhouse amounts separate because the two sources don't always report the same expenses in the same way.

## How I Checked My Data

I used Python to compare the numbers in my dataset with the figures I had saved from the sources. I also went through some of the original NCAA financial reports to better understand where the numbers came from.

My checks included:

- Checking for duplicate records and missing amounts.
- Checking Big Ten membership for each school based on the fiscal year.
- Comparing 50 records with the saved Knight-Newhouse tables.
- Comparing all 36 football coaching compensation records with the saved source figures.
- Adding together individual NCAA report lines and comparing them with the larger Knight-Newhouse categories.
- Comparing the 2025 expenses reported by EADA and Knight-Newhouse.

All 86 saved source comparisons matched my dataset, including the blank Purdue entry. My Python script also found no structural issues with the data.

This doesn't mean every number reported by the universities is accurate. My code checks the figures I saved and doesn't independently verify every original financial report.

More information about these comparisons is in my [Milestone 2 documentation](milestone2.md) and [validation results](validation_output.txt).

## How My Dataset and Audit Connect

My spending dataset shows how much schools reported spending, while my audit helped me understand what was included in those amounts.

For example, my dataset showed how much Illinois spent on facilities, debt service and equipment in 2024. After going through the individual lines in the NCAA report, I found how much of the total went toward overhead, debt payments and equipment. I wouldn't have known this from looking at my original dataset alone.

This helped me better understand where the money was going and what information was missing from the spending totals.

## What I Found

One of the most interesting things I found was how much information gets left out when expenses are grouped into larger categories.

Illinois reported almost $48 million in facilities, debt service and equipment in 2024. When I first saw this number, I thought most of the money went toward improving athletic facilities. After looking at the original report, I found that around $24.6 million went toward overhead and administration.

![Illinois and Purdue facilities spending comparison](images/facilities.png)

I also found a difference of over $15 million between Illinois's 2025 expenses reported by EADA and Knight-Newhouse. I was able to match the Knight-Newhouse amount with Illinois's original NCAA report, but I wasn't able to figure out exactly why the two sources reported different totals.

I go into more detail about these findings in my [data essay](data-essay.qmd).

## How the Readings Connected to My Project

Jones (2020) looked at college athletics financial data using Benford's Law. This connected to my project because I was also using code to check financial data. My checks were much simpler, but the reading helped me understand why passing a data check doesn't necessarily mean every reported number is accurate.

Lawrence, Gabriel and Tuttle (2010) discussed how athletic departments divide shared expenses between different sports. I thought about this when I found that Illinois had $23.1 million in overhead expenses without specifying which sports the money went toward.

Smith, Burt and Gentile (2019) also discussed how athletic departments account for shared expenses. This helped me understand why two schools might spend similar amounts but report different expenses for individual sports depending on how they divide their costs.

These readings helped me better understand why I needed to look at how the numbers were reported before comparing how much each school spent.

## Limitations

There were a few things I wasn't able to fully figure out during this project.

- I wasn't able to access Purdue's original NCAA financial report because the document requires a subscription. I compared my data with the figures I had saved from Extra Points instead.
- Northwestern and USC didn't have 2025 expense amounts available in the Knight-Newhouse profiles I used.
- The Big Ten expanded in August 2024, so my earlier comparisons don't include all 18 current schools.
- I didn't adjust the spending amounts for inflation.
- I wasn't able to explain the entire difference between Illinois's 2025 EADA and Knight-Newhouse expenses.
- The spending totals don't tell me exactly how much individual athletes, coaches or companies received.
- The reporting periods aren't necessarily the same for every school, even when the fiscal year is the same.

I kept these limitations in mind when making comparisons and tried not to make claims beyond what my data showed.

## How to Run My Code

Download the files in my folder and keep them together.

To run my Python script, open a terminal in the folder and enter:

    python3 check_dataset.py

This checks the CSV files and updates `validation_output.txt`. The script only uses Python's standard library, so no additional packages are needed.

To run my notebook, open `spending_analysis.ipynb` in Jupyter Notebook or VS Code and run the cells in order using Python 3.

The notebook uses Matplotlib for the visualization. If you don't already have Matplotlib installed, run:

    python3 -m pip install matplotlib

The notebook also has an optional check using saved source files from our group's [Brayden folder](../Brayden/source_cache/). If those files aren't available, the notebook skips that check.

If you want to view the formatted version of my essay and have Quarto installed, run:

    quarto render data-essay.qmd

## Reusing My Data

Our [group license](https://github.com/CultureAsData-UIUC/is310-fall-2026-group-b3/blob/main/LICENSE) covers original writing, figures and data contributions under CC BY 4.0 and original code under the MIT License.

If someone wants to use my dataset, they should give credit to the original authors, follow the applicable license requirements and explain any changes they make. The original financial reports and third-party data still have their own terms of use.

I would also recommend going through the source links and the `analysis_subset` column before making any new comparisons. Some of the expenses overlap, and the reporting categories change between years. Missing amounts should also be kept separate from reported amounts of zero.

### Suggested Citation

Penaganti, A. (2026, December 18). *What Big Ten Spending Numbers Leave Out*. IS 310, Group B3, University of Illinois Urbana-Champaign. [Project Folder](https://github.com/CultureAsData-UIUC/is310-fall-2026-group-b3/tree/main/Abhinav).

## Scholarly Sources

Jones, W. A. (2020). A Benford analysis of National Collegiate Athletic Association Division I finance data. *Journal of Sports Economics, 21*(3), 234-255. https://doi.org/10.1177/1527002519887430

Lawrence, H. J., Gabriel, E. A., & Tuttle, L. E. (2010). Using activity-based costing to create transparency and consistency in accounting for Division I intercollegiate athletics. *Journal of Intercollegiate Sport, 3*(2), 366-381. https://doi.org/10.1123/jis.3.2.366

Smith, J., Burt, I., & Gentile, M. (2019). The role of activity based accounting in athletic departments: Theory, research questions, and an empirical test. *The BRC Academy Journal of Business, 9*(1), 1-32. https://doi.org/10.15239/j.brcacadjb.2019.09.01.ja01

## AI Use

I used ChatGPT throughout the project to help organize my data, find sources, write and test some of my Python code and revise my writing. More information about how I used ChatGPT is in my [AI use log](ai-use-log.md).
