# The Business of College Sports

IS 310 | Group B3 | Fall 2026

## About Our Project

Our group looked at how money moves through college sports. We focused on where athletic departments get their money, what they spend it on, how smaller schools get paid to play bigger programs and how college athletes' NIL valuations compare to their NFL contracts.

One of the main things we wanted to understand was how much information gets left out when looking at financial totals. Different sources might report similar numbers, but those numbers might represent different things.

The main types of data we worked with were college athletics financial reports, existing financial databases, football game records, payments between schools, NIL valuations and NFL contract information. We mainly focused on the 2024-25 school year but also looked at other years to make comparisons.

## Individual Projects

### Brayden - Athletic Revenue

Brayden looked at how money comes into Big Ten athletic programs and how financial information is reported across different sources. He used EADA, Knight-Newhouse and ProPublica's Form 990 data to look at finances at both the school and conference levels.

For his audit, he compared how these sources organize and report financial information. He wanted to understand why different sources sometimes report different numbers for the same school and what information each source leaves out.

- [Project README](Brayden/README.md)
- [Data Essay](Brayden/data-essay.qmd)
- [Final Dataset](Brayden/big_ten_finance_final.csv)
- [Audit Data](Brayden/filing_checks.csv)
- [Jupyter Notebook](Brayden/finance_analysis.ipynb)
- [All Project Files](Brayden/)

### Abhinav - Athletic Spending

Abhinav looked at where athletic department money goes after schools bring it in. His final dataset contains 122 spending records covering 18 Big Ten schools. He looked at spending categories such as coaching compensation, facilities, recruiting and scholarships.

For his audit, he compared Knight-Newhouse data with original NCAA financial reports and EADA data. He wanted to better understand what was included in each spending category and how differences in financial reporting affect comparisons between schools.

- [Project README](Abhinav/README.md)
- [Data Essay](Abhinav/data-essay.qmd)
- [Final Dataset](Abhinav/athletic_spending.csv)
- [Source Checks](Abhinav/source_checks.csv)
- [Financial Report Lines](Abhinav/report_lines.csv)
- [Jupyter Notebook](Abhinav/spending_analysis.ipynb)
- [All Project Files](Abhinav/)

### Chenglin - Guarantee Games

Chenglin's project focuses on guarantee games, where one school pays another school to play them. His research looks at payments between FBS and FCS schools and how those payments relate to game results.

For his audit, he is looking at information missing from traditional college football datasets. Most game records show the teams and final score but leave out the payments behind these matchups.

- [Project README](Chenglin/README.md)
- [Dataset](Chenglin/guarantee_games.csv)
- [All Project Files](Chenglin/)

### Vedant - NIL Valuations and NFL Contracts

Vedant looked at how college athletes' NIL valuations compare to their NFL rookie contracts. His final dataset includes the first 50 picks of the 2025 NFL Draft using data from On3, Spotrac and Over the Cap.

For his audit, he looked at what each source was measuring, where NIL valuations were missing and why different websites sometimes reported different contract amounts for the same player. He also looked at the difference between an athlete's estimated NIL value and the amount a team agreed to pay them.

- [Project README](Vedant/Vedant/README.md)
- [Data Essay](Vedant/Vedant/data-essay.qmd)
- [Final Dataset](Vedant/Vedant/data/nfl_2025_draft_valuation_to_contract.csv)
- [Source Checks](Vedant/Vedant/data/source_checks.csv)
- [Audit Write-Up](Vedant/Vedant/audit.md)
- [Jupyter Notebook](Vedant/Vedant/notebooks/valuation_to_contract_audit.ipynb)
- [All Project Files](Vedant/Vedant/)

## How Our Projects Connect

Each of our projects looks at a different part of college sports finances. Brayden looked at where the money comes from, Abhinav looked at where the money goes, Chenglin looked at payments between schools and Vedant looked at how college athletes' NIL valuations compare to their NFL contracts.

We noticed some similar problems across our individual projects. Brayden found differences in the financial totals reported by different sources, Abhinav found spending categories that grouped several different expenses together, Chenglin found missing payment information and Vedant found differences in how websites reported player valuations and contract amounts.

These findings helped us understand why we needed to look at where our data came from and what the numbers meant before making comparisons.

## Scholarly Context

Cheslock and Knight (2015) looked at the differences in revenue and spending across college athletic departments and how these differences affect universities and their students. This connects to both Brayden's and Abhinav's projects because they looked at how schools bring in money and how they spend it.

Delaney and Kearney (2022) discussed college sports television networks and their relationship with institutional subsidies. This connects to Brayden's research on where athletic departments get their money.

Jones (2020) studied college athletics financial data using Benford's Law. This connects to our projects because we used code to check financial data but also had to look at the original sources to understand the results.

Lawrence, Gabriel and Tuttle (2010) and Smith, Burt and Gentile (2019) discussed how athletic departments organize and divide shared expenses. These readings helped explain why schools might report different expenses even when they spend their money in similar ways.

Ballou and Nordstrom (2020) and Faure and Cranor (2010) looked at guarantee games and the risks involved for athletes on smaller teams. These readings connect to Chenglin's project because guarantee games involve more than the payment amount and final score.

Toma (2010) discussed why universities invest in college athletics and how their decisions relate to institutional goals. This provides more context for understanding the financial decisions schools make.

Penrose (2023) discussed the difficulty of determining a fair market value for NIL. This connects to Vedant's project because the NIL valuations he collected are estimates rather than amounts athletes were paid.

Gitelman (2013) and D'Ignazio and Klein (2020) discussed the importance of understanding how data is collected and the context behind the numbers. This connects to our projects because we all had to make decisions about how to organize and interpret our financial data.

More information about how we used these readings is included in our individual projects.

## Collective Principles

Based on the research and discussions leading up to our group presentation, we came up with four principles for working with college sports financial data.

### 1. Understand Who's Paying and Where the Money Goes

Before looking at financial totals, we think it's important to understand who is paying the money, who is receiving it and what the money is being used for. One spending category might include several different types of expenses.

### 2. Understand What the Numbers Mean Before Comparing Them

Different sources might report different numbers for the same school or athlete. Before comparing those numbers, it's important to understand what each source includes and how the data was collected.

### 3. Explain What's Missing From the Data

Missing information should be documented instead of ignored or treated as zero. We came across several examples where information was unavailable or where a source did not provide enough detail to explain a number.

### 4. Use Coding to Check the Data, But Don't Rely on It for Everything

We used code to check our datasets and make comparisons, but we also needed to go through the original sources. Passing a data check doesn't always mean the reported numbers are accurate or tell the full story.

Abhinav, Brayden and Chenglin explained these principles in more detail during the final group presentation on December 8 and in the written group principles.

- [Written Collective Principles](Group%20Principles/Group-Principles.md)
- [Final Group Presentation](Group%20Principles/)

## Group Collaboration and Work Log

Each group member was responsible for their own dataset, audit and data essay.

Abhinav, Brayden and Chenglin communicated through the group chat and during class. They shared their findings and used examples from their individual projects to come up with the four collective principles. They also worked together on the final slideshow, divided up the speaking parts and practiced before the presentation.

Our work log includes the dates of our meetings, what we worked on, the decisions we made and who contributed to each part of the group project.

[Group Work Log](group-work-log.md)

## Repository Organization

We organized our GitHub repository so someone interested in our research would be able to find the individual projects and group materials.

- [Brayden](Brayden/): Athletic revenue data, audit, essay, code and documentation.
- [Abhinav](Abhinav/): Athletic spending data, audit, essay, code and documentation.
- [Chenglin](Chenglin/): Guarantee games research and project files.
- [Vedant](Vedant/Vedant/): NIL valuations, NFL contracts, audit, essay, code and documentation.
- [Group Principles](Group%20Principles/): Our written collective principles and final presentation.
- [Group Work Log](group-work-log.md): A record of our meetings, decisions and individual contributions.
- [License](LICENSE): Information about how our work should be reused.

## Reusing Our Work

Each individual project folder contains more information about the data sources, how the datasets were created, how to run the code and what limitations to keep in mind when using the data.

We would recommend reading the individual documentation and our collective principles before using the datasets to make new comparisons.

Our original writing, figures and data contributions are licensed under CC BY 4.0. Our original code is licensed under the MIT License. Anyone reusing our work should give credit to the original authors and explain any changes they make.

Data collected from outside sources is still subject to the original source's terms.

[Group License](LICENSE)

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
- [ProPublica - Big Ten Conference Form 990](https://projects.propublica.org/nonprofits/organizations/363640583/202641209349301874/full)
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

More detailed information about our sources is included in our individual READMEs and data essays.
