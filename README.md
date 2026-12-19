# The Business of College Sports

IS 310 | Group B3 | Fall 2026

## About Our Project

When we first started talking about ideas for our group project, we were all interested in looking at the financial side of college sports. With how much money is involved in college athletics today, we wanted to get a better understanding of where all the money comes from and where it goes.

We each decided to focus on a different part of college sports finances. Our projects cover athletic revenue, athletic spending, payments between schools and how college athletes' NIL valuations compare to their NFL contracts.

Going into the project, we expected most of our work to involve finding financial information and comparing numbers. As we started going through our sources, we realized how much the way schools and other organizations report financial information affects those comparisons.

Throughout the semester, we worked with university financial reports, college athletics databases, football game records, news articles, NIL valuations and NFL contract information. We mainly focused on the 2024-25 school year, although some of us included other years to see how things changed over time.

## Individual Projects

### Brayden Levinson - Athletic Revenue

Brayden wanted to find out how much money each Big Ten school brings in through athletics. He collected financial information from EADA and Knight-Newhouse for all 18 schools during the 2024-25 school year. His final dataset includes 108 records covering six financial measures.

While collecting his data, he noticed the two sources sometimes reported different totals for the same school. For his audit, he went through university financial reports to see where those differences came from. He also looked at how schools reported revenue without assigning the money to a specific sport.

- [Project README](Brayden/README.md)
- [Data Essay](Brayden/data-essay.qmd)
- [Final Dataset](Brayden/big_ten_finance_final.csv)
- [Revenue Audit Data](Brayden/knight_revenue_sources.csv)
- [Financial Report Checks](Brayden/filing_checks.csv)
- [Case Review](Brayden/case_review.md)
- [Jupyter Notebook](Brayden/finance_analysis.ipynb)
- [All Project Files](Brayden/)

### Abhinav Penaganti - Athletic Spending

Abhinav was interested in how much Big Ten schools spend on athletics and where their money goes. He collected 122 spending records across 18 schools, including expenses for coaching, facilities, recruiting and scholarships. He also compared football spending and coaching expenses across different years.

One of the things he noticed was how many different expenses schools grouped into a single spending category. For his audit, he went through original NCAA financial reports to see what made up some of the larger totals on Knight-Newhouse. He also compared the expenses reported by EADA and Knight-Newhouse for the 2024-25 school year.

- [Project README](Abhinav/README.md)
- [Data Essay](Abhinav/data-essay.qmd)
- [Final Dataset](Abhinav/athletic_spending.csv)
- [Source Checks](Abhinav/source_checks.csv)
- [Financial Report Lines](Abhinav/report_lines.csv)
- [Audit and Additional Documentation](Abhinav/milestone2.md)
- [Jupyter Notebook](Abhinav/spending_analysis.ipynb)
- [Python Script](Abhinav/check_dataset.py)
- [All Project Files](Abhinav/)

### Chenglin Chu - Guarantee Games

Chenglin's project focuses on guarantee games between FBS and FCS schools during the 2024 college football season. His final custom dataset includes 50 games and 21 fields documenting sporting results, financial evidence, source provenance and uncertainty.

His audit compares the custom dataset with the documented CollegeFootballData (CFBD) Games schema. Of the 21 custom fields, 10 have no direct counterpart in the CFBD schema. The project also distinguishes reported payouts, contract-based amounts and independently confirmed payments.

- [Project README](Chenglin/README.md)
- [Data Essay](Chenglin/data-essay.qmd)
- [Final Dataset](Chenglin/guarantee_games.csv)
- [Audit Write-Up](Chenglin/cfbd_audit.md)
- [Schema Audit Data](Chenglin/cfbd_schema_audit.csv)
- [Jupyter Notebook](Chenglin/cfbd_audit.ipynb)
- [Python Audit Script](Chenglin/cfbd_audit.py)
- [Dataset Validation Script](Chenglin/check_dataset.py)
- [Visualizations](Chenglin/images/)
- [All Project Files](Chenglin/)
### Vedant Patel - NIL Valuations and NFL Contracts

Vedant wanted to see how college athletes' NIL valuations compared to the contracts they signed after entering the NFL. He collected information on the first 50 players selected in the 2025 NFL Draft using On3, Spotrac and Over the Cap.

While comparing the websites, he found several players with missing NIL valuations and differences in the contract amounts reported for the same player. His audit looks at how each website came up with its figures and what those numbers tell us about an athlete's earnings.

- [Project README](Vedant/Vedant/README.md)
- [Data Essay](Vedant/Vedant/data-essay.qmd)
- [Final Dataset](Vedant/Vedant/data/nfl_2025_draft_valuation_to_contract.csv)
- [Source Checks](Vedant/Vedant/data/source_checks.csv)
- [Data Dictionary](Vedant/Vedant/data/field_dictionary.csv)
- [Audit Write-Up](Vedant/Vedant/audit.md)
- [Jupyter Notebook](Vedant/Vedant/notebooks/valuation_to_contract_audit.ipynb)
- [All Project Files](Vedant/Vedant/)

## How Our Projects Connect

When we started sharing our findings with each other, we realized we were running into some of the same problems even though we were working with different types of financial information.

For example, Brayden found a difference of around $20 million between the athletic revenue Illinois reported through EADA and Knight-Newhouse. Abhinav ran into a similar problem when comparing Illinois's expenses and found a difference of over $15 million between the same two sources.

Chenglin had difficulties finding records showing whether schools received the amounts reported in news articles. Vedant also had to figure out why two websites sometimes listed different amounts for the same NFL contract.

One thing we all took away from our research was how easy it would have been to collect the numbers from the first website we found and use them without looking any further. Going back through the reports and comparing different sources helped us understand what we were looking at and what we still couldn't explain.

## How Our Readings Helped With Our Research

Some of the readings we used throughout the semester helped us better understand the financial information we were collecting and why schools sometimes reported similar expenses and revenue differently.

Cheslock and Knight (2015) looked at how differences in athletic revenue and spending affect universities and their students. Delaney and Kearney (2022) looked more specifically at college sports television networks and how they affect the financial support athletic departments receive. Both readings helped us understand where schools get their money and why some athletic programs rely more heavily on university funding than others.

Lawrence, Gabriel and Tuttle (2010) and Smith, Burt and Gentile (2019) discussed how athletic departments divide shared expenses between different sports. This came up in Abhinav's research when he found over $23 million in overhead expenses at Illinois without a specific sport listed.

Jones (2020) used Benford's Law to look for unusual patterns in college athletics financial data. We thought about this reading when checking our own datasets because passing a computational check didn't necessarily mean every number reported by a school was accurate.

Ballou and Nordstrom (2020) and Faure and Cranor (2010) looked at guarantee games and some of the risks smaller football programs take when agreeing to play larger schools. Toma (2010) also discussed why universities choose to invest in athletics. These readings helped explain some of the reasons schools make financial decisions that might seem unusual when looking at the numbers alone.

Penrose (2023) discussed the difficulty of determining a fair market value for NIL. This came up in Vedant's project when comparing estimated NIL valuations with the amounts listed in NFL contracts.

Gitelman (2013) and D'Ignazio and Klein (2020) discuss how people's decisions influence the way data is collected and presented. Throughout our projects, we each had to decide which records to include, how to organize our information and what to do when something was missing. Those decisions affected the comparisons we were able to make.

We go into more detail about the readings and how we used them in our individual projects.

## Collective Principles

After going through our individual datasets and discussing some of the problems we ran into, we came up with four principles we would recommend to anyone working with college sports financial data.

### 1. Understand Who's Paying and Where the Money Goes

When looking at how much a school spends, we recommend going through the individual expenses whenever possible. For example, Illinois reported almost $48 million under facilities, debt service and equipment in 2024. After looking at the original financial report, we found over half of that amount went toward overhead and administration. Even with the additional information, we still couldn't identify everyone who received the money.

### 2. Understand What the Numbers Mean Before Comparing Them

Before comparing financial information from different sources, researchers should check which expenses or revenue categories each source includes and which time period the numbers cover. We found several examples where two sources reported different totals for the same school and year. Looking at the reporting instructions and original documents helped explain some of those differences.

### 3. Explain What's Missing From the Data

We recommend keeping track of missing information and explaining why certain amounts are unavailable whenever possible. For example, Knight-Newhouse didn't have 2025 athletic financial totals available for Northwestern or USC in the profiles we used. Entering zero for those schools would have made their financial information misleading, so we left those amounts blank.

### 4. Use Coding to Check the Data, But Don't Rely on It for Everything

We used Python throughout our projects to check for duplicate records, missing information and differences between our datasets and the figures we collected. One example of why we still needed to review the original sources was Purdue's football spending. The spending table showed a 100% decrease, even though Purdue's individual profile showed the school spent over $31 million that year. Our code confirmed the original table was copied correctly, but we had to go back to the website to figure out what happened.

Abhinav, Brayden and Chenglin presented these four principles in class on December 8, 2026. Our written group principles include more examples from our projects, how we developed each principle and what we would recommend future researchers do when working with similar financial records.

- [Written Collective Principles](Group%20Principles/Group-Principles.md)
- [Final Group Presentation](Group%20Principles/)

## Group Collaboration and Work Log

At the beginning of the semester, we divided up our research based on which parts of college sports finances we were most interested in. Each group member was responsible for collecting their own data, completing an audit and writing an individual data essay.

Abhinav, Brayden and Chenglin worked together during class and through the group chat to develop the four collective principles. They shared examples from their research, put together the slideshow and reviewed each other's work before the presentation.

Our group work log includes when we met, what we discussed, the decisions we made and who worked on each part of the project.

[Group Work Log](group-work-log.md)

## Repository Organization

Each group member has a separate folder containing their individual research and project files. We kept our group principles, presentation and work log together in the main repository so they're easy to find.

| Folder or File | What's Inside |
|---|---|
| [Brayden](Brayden/) | Athletic revenue data, financial reporting audit, essay, code and documentation |
| [Abhinav](Abhinav/) | Athletic spending data, financial reporting audit, essay, code and documentation |
| [Chenglin](Chenglin/) | Guarantee games research, payment information and supporting files |
| [Vedant](Vedant/Vedant/) | NIL valuations, NFL contract comparisons, audit, essay, code and documentation |
| [Group Principles](Group%20Principles/) | Our written group principles and the eight slides from our final presentation |
| [Group Work Log](group-work-log.md) | Meeting dates, decisions and individual contributions |
| [Instructor Feedback](instructor_feedback_milestone1.md) | Feedback we received on our original group topic and research plans |
| [License](LICENSE) | Information about sharing and reusing our work |

## How to Use Our Data

If you're interested in one of our projects, we recommend starting with the README in that person's folder. Each of us worked with different sources and made different decisions about how to organize our data.

The CSV files contain the data we collected and the results of our comparisons. The Python scripts and Jupyter notebooks show how we checked our work, calculated differences and created our visualizations. Instructions for running the code are included in the individual project documentation.

There are a few things we would recommend keeping in mind when using our data:

- Check which schools, athletes, games and years are included in each dataset.
- Read how the original source defines each financial category before comparing amounts.
- Keep missing amounts separate from reported zeros.
- Check for overlapping expenses before adding spending totals together.
- Keep estimated values, reported payments and confirmed payments separate.
- Check whether the amounts have been adjusted for inflation when comparing different years.
- Review the limitations we included in our individual documentation before using the data for another project.

## License and Reuse

Our original writing, figures, presentation materials and data contributions are covered by the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

Our original Python scripts and code in Jupyter notebooks are covered by the MIT License.

Anyone using our work should credit the original authors, include the appropriate license information and explain any changes they make. We also recommend citing the individual dataset or essay being used.

The financial reports, databases, news articles and other outside sources we used still have their own terms of use.

[View Our Full Repository License](LICENSE)

## Sources

### Scholarly Sources

Ballou, D. E., & Nordstrom, H. E. (2020). Safety of college football student-athletes: Playing guarantee games against superior opponents. *Journal for the Study of Sports and Athletes in Education, 14*(2), 83–99. [Article](https://doi.org/10.1080/19357397.2020.1768035)

Cheslock, J. J., & Knight, D. B. (2015). Diverging revenues, cascading expenditures, and ensuing subsidies: The unbalanced and growing financial strain of intercollegiate athletics on universities and their students. *The Journal of Higher Education, 86*(3), 417–447. [Article](https://doi.org/10.1080/00221546.2015.11777370)

Delaney, J. A., & Kearney, T. D. (2022). TV networks for college sports: Implications for institutional subsidies. *Research in Higher Education, 63*(7), 1158–1203. [Article](https://doi.org/10.1007/s11162-022-09684-w)

D'Ignazio, C., & Klein, L. F. (2020). *Data feminism*. MIT Press. [Book](https://doi.org/10.7551/mitpress/11805.001.0001)

Faure, C. E., & Cranor, C. (2010). Pay for slay: An examination of the repercussions of the big money game on the little guy in college football. *Journal of Issues in Intercollegiate Athletics, 3*, 194–210. [Article](https://scholarcommons.sc.edu/jiia/vol3/iss1/11/)

Gitelman, L. (Ed.). (2013). *"Raw data" is an oxymoron*. MIT Press.

Jones, W. A. (2020). A Benford analysis of National Collegiate Athletic Association Division I finance data. *Journal of Sports Economics, 21*(3), 234–255. [Article](https://doi.org/10.1177/1527002519887430)

Lawrence, H. J., Gabriel, E. A., & Tuttle, L. E. (2010). Using activity-based costing to create transparency and consistency in accounting for Division I intercollegiate athletics. *Journal of Intercollegiate Sport, 3*(2), 366–381. [Article](https://doi.org/10.1123/jis.3.2.366)

Penrose, M. (2023). The NCAA's challenge in determining NIL market value. *Oklahoma Law Review, 76*(1), 203. [Article](https://digitalcommons.law.ou.edu/olr/vol76/iss1/9)

Smith, J., Burt, I., & Gentile, M. (2019). The role of activity based accounting in athletic departments: Theory, research questions, and an empirical test. *The BRC Academy Journal of Business, 9*(1), 1–32. [Article](https://doi.org/10.15239/j.brcacadjb.2019.09.01.ja01)

Toma, J. D. (2010). Intercollegiate athletics, institutional aspirations, and why legitimacy is more compelling than sustainability. *Journal of Intercollegiate Sport, 3*(1), 51–68. [Article](https://doi.org/10.1123/jis.3.1.51)

### Data Sources and Financial Reports

- [Knight-Newhouse College Athletics Database](https://knightnewhousedata.org/)
- [Knight-Newhouse Big Ten Data](https://knightnewhousedata.org/fbs/big-ten)
- [Knight-Newhouse Methodology](https://knightnewhousedata.org/about-the-data)
- [Knight-Newhouse 2024 Athletic Expenses](https://knightnewhousedata.org/reports/58d7a6f8)
- [Knight-Newhouse Football Spending Comparison](https://knightnewhousedata.org/reports/3c45c499)
- [Equity in Athletics Data Analysis (EADA)](https://ope.ed.gov/athletics/)
- [University of Illinois FY2024 NCAA Financial Report](https://s3.us-east-2.amazonaws.com/sidearm.nextgen.sites/fightingillini.com/documents/2025/1/23/UIUC_NCAA_Report_Final_1.15.25.pdf)
- [University of Illinois FY2025 NCAA Financial Report (Revised)](https://fightingillini.com/documents/download/2026/1/29/FY25_IL_NCAA_Full_Report__Revised_1-22-26_.pdf#page=92)
- [University of Illinois FY2025 Statement of Revenues and Expenses](https://fightingillini.com/documents/download/2026/2/13/FY25_AUP_-_Final_6_30_25.pdf)
- [Pennsylvania State University FY2025 NCAA Financial Report](https://storage.googleapis.com/gopsusports-prod/2026/02/05/IW8b4ZXbrdkZIDoc9OFKuwsOMrNWoYNqwPs8w3Gl.pdf#page=103)
- [Extra Points Library](https://library.extrapointsmb.com/view/6663)
- [CollegeFootballData](https://collegefootballdata.com/)
- [FBSchedules](https://fbschedules.com/)
- [Front Office Sports](https://frontofficesports.com/article/college-footballs-guarantee-games-high-risks-and-higher-payouts/)
- [On3 NIL Valuation Methodology](https://www.on3.com/nil/news/about-on3-nil-valuation-per-post-value/)
- [Spotrac](https://www.spotrac.com/)
- [Over the Cap](https://overthecap.com/)
- [2025 NFL Draft](https://en.wikipedia.org/wiki/2025_NFL_draft)

More information about our sources and how we used them is available in our individual READMEs and data essays.
