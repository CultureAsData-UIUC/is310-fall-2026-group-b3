"""Check my spending data and print the results.

Run from this folder: python3 check_dataset.py
"""
import csv
from collections import Counter
from pathlib import Path

FOLDER = Path(__file__).resolve().parent


def load_csv(filename):
    with (FOLDER / filename).open(newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def money(value):
    return f"${int(value):,}" if value else "N/A"


def main():
    rows = load_csv("athletic_spending.csv")
    checks = load_csv("source_checks.csv")
    problems = []
    ids = [r["record_id"] for r in rows]
    if len(ids) != len(set(ids)):
        problems.append("Duplicate record IDs")
    key = [(r["school"], r["fiscal_year"], r["analysis_subset"], r["source"], r["category"]) for r in rows]
    if len(key) != len(set(key)):
        problems.append("Duplicate school/year/category/source combinations")

    expected = {"department_categories": 24, "football_total": 26,
                "football_coaching_compensation": 36, "department_expense_totals_2025": 36}
    counts = Counter(r["analysis_subset"] for r in rows)
    if counts != expected:
        problems.append("Unexpected number of rows in one or more analysis groups")

    for r in rows:
        record = r["record_id"]
        if not r["school"] or not r["source_url"].startswith("https://"):
            problems.append(record + ": missing school or source URL")
        try:
            year = int(r["fiscal_year"])
            if year < 2020 or year > 2025:
                problems.append(record + ": year outside the sample")
        except ValueError:
            problems.append(record + ": invalid year")
        if r["amount_usd"]:
            try:
                if int(r["amount_usd"]) < 0:
                    problems.append(record + ": negative expense")
            except ValueError:
                problems.append(record + ": invalid dollar amount")
        elif r["value_status"] not in {"N/A", "not_shown_for_2025", "not_shown_on_profile"}:
            problems.append(record + ": missing amount without an explanation")
        if r["share_pct"]:
            try:
                if not 0 <= float(r["share_pct"]) <= 100:
                    problems.append(record + ": invalid percentage")
            except ValueError:
                problems.append(record + ": invalid percentage")

    # These columns are my own reading of each figure, not values the sources report.
    interpretive_fields = ["payer_actor", "recipient_or_beneficiary", "interpretation",
                           "financial_relationship", "interpretive_limit"]
    for r in rows:
        for field in interpretive_fields + ["ncaa_report_lines"]:
            if not r.get(field, "").strip():
                problems.append(r["record_id"] + ": missing " + field)

    sample_2025 = [r for r in rows if r["analysis_subset"] == "department_expense_totals_2025"]
    if Counter(r["source"] for r in sample_2025) != {"EADA": 18, "Knight-Newhouse": 18}:
        problems.append("The 2025 group needs one EADA and one Knight-Newhouse row per school")
    if len({r["school"] for r in sample_2025}) != 18:
        problems.append("The 2025 group needs eighteen different schools")

    subset_schools = {s: len({r['school'] for r in rows if r['analysis_subset']==s}) for s in expected}
    if subset_schools != {"department_categories":2, "football_total":13,
                          "football_coaching_compensation":6, "department_expense_totals_2025":18}:
        problems.append("Unexpected school coverage within a group")

    # Big Ten membership by fiscal year. The four new schools joined in
    # August 2024 (FY2025). Earlier sample years had fourteen members.
    # Sources: https://bigten.org/wvb/article/blt257197176c07308f/
    #          https://bigten.org/news/2025/8/29/2025-8-29-blog-big-ten-expansion-timeline-and-history-37958.aspx
    big_ten_old = {
        "University of Illinois Urbana-Champaign", "Indiana University, Bloomington",
        "University of Iowa", "University of Maryland, College Park",
        "University of Michigan", "Michigan State University",
        "University of Minnesota, Twin Cities", "University of Nebraska-Lincoln",
        "Northwestern University", "The Ohio State University",
        "Pennsylvania State University", "Purdue University",
        "Rutgers, The State University of New Jersey-New Brunswick",
        "University of Wisconsin-Madison",
    }
    new_members = {
        "University of Oregon", "University of California, Los Angeles",
        "University of Southern California", "University of Washington",
    }
    membership_checked = 0
    for r in rows:
        if not r["fiscal_year"].isdigit():
            continue
        year = int(r["fiscal_year"])
        members = big_ten_old | new_members if year >= 2025 else big_ten_old
        if r["school"] in members:
            membership_checked += 1
        else:
            problems.append(r["record_id"] + ": school not in Big Ten for this fiscal year")
    if len(big_ten_old) != 14 or len(big_ten_old | new_members) != 18:
        problems.append("Historical Big Ten member sets have an unexpected size")

    for school in ("University of Illinois Urbana-Champaign", "Purdue University"):
        same_year = [r for r in rows if r["analysis_subset"] == "department_categories" and r["school"] == school]
        if len(same_year) != 12 or abs(sum(float(r["share_pct"]) for r in same_year) - 100) > 0.06:
            problems.append(school + ": FY2024 percentages don't add up to 100%")

    by_id = {r["record_id"]: r for r in rows}
    check_types = Counter(c["check_type"] for c in checks)
    if check_types != {"public_table": 50, "coaching_chart": 36}:
        problems.append("Unexpected source-check counts")
    if len(set(c["record_id"] for c in checks)) != len(checks):
        problems.append("Duplicate source-check IDs")
    completed, pending, coaching_matched = 0, 0, 0
    for check in checks:
        record_id = check["record_id"]
        related = by_id.get(record_id)
        if not related:
            problems.append(record_id + ": source check has no dataset row")
            continue
        if check["check_type"] == "public_table":
            if check["result"] != "match":
                problems.append(record_id + ": saved table check is not marked as a match")
            expected_amount = check["amount_in_source_usd"]
            if expected_amount == "N/A":
                expected_amount = ""
            if related["amount_usd"] != expected_amount:
                problems.append(record_id + ": saved table amount differs from dataset")
            if check["share_in_source_pct"] and related["share_pct"] != check["share_in_source_pct"]:
                problems.append(record_id + ": saved percentage differs from dataset")
            completed += 1
        elif check["check_type"] == "coaching_chart":
            if check["result"] == "needs_review":
                pending += 1
                if check["amount_in_source_usd"]:
                    problems.append(record_id + ": unreviewed amount should stay blank")
            elif check["result"] == "match":
                if check["amount_in_source_usd"] != related["amount_usd"]:
                    problems.append(record_id + ": coaching chart amount differs")
                else:
                    completed += 1
                    coaching_matched += 1
            elif check["result"] == "difference":
                completed += 1
                problems.append(record_id + ": flagged coaching difference")
            else:
                problems.append(record_id + ": unknown review status")

    if pending:
        problems.append(f"{pending} coaching checks still pending")
    if completed != 86:
        problems.append(f"Expected 86 completed saved checks, found {completed}")

    # Rebuild the Illinois football coaching totals from the football column.
    # Do not add department amounts or non-football bonuses from line 42A.
    report_lines = load_csv("report_lines.csv")
    coaches = [r for r in rows if r["analysis_subset"] == "football_coaching_compensation"]
    if any(r["ncaa_report_lines"] != "22, 23, 41A (football column)" for r in coaches):
        problems.append("Check the NCAA line references for football coaching")
    coaching_notes = []
    for year in ("2024", "2025"):
        parts = [r for r in report_lines if r["school"] == "Illinois"
                 and r["scope"] == "football" and r["fiscal_year"] == year
                 and r["line"] in {"22", "23", "41A"}]
        if Counter(r["line"] for r in parts) != Counter(["22", "23", "41A"]):
            problems.append("Missing or repeated Illinois coaching line in " + year)
            continue
        total = sum(int(r["amount_usd"]) for r in parts)
        values = [r["amount_usd"] for r in coaches if r["fiscal_year"] == year
                  and r["school"] == "University of Illinois Urbana-Champaign"]
        if values != [str(total)]:
            problems.append("Illinois football coaching total differs in " + year)
        coaching_notes.append(f"  FY{year} football, lines 22 + 23 + 41A: {money(str(total))}")

    # Keep the 2024 expense categories separate from the other totals.
    dept = {(r["school"], r["category"]): r for r in rows if r["analysis_subset"] == "department_categories"}
    illinois = "University of Illinois Urbana-Champaign"
    purdue = "Purdue University"
    comparisons = []
    for category in ("Facilities, Debt Service, and Equipment", "Coaches Compensation"):
        a, b = dept[(illinois, category)], dept[(purdue, category)]
        comparisons.append(f"  FY2024 {category}: Illinois {money(a['amount_usd'])}; Purdue {money(b['amount_usd'])}")

    # Figures noted from Illinois's FY2024 NCAA report.
    # Add up the NCAA lines and compare with the Knight-Newhouse categories.
    # The script uses saved numbers, not a live PDF download.
    illinois_ncaa = {
        "Facilities, Debt Service, and Equipment": [3072913, 19985106, 24609855, 0],
        "Coaches Compensation": [34593992, 0, 0],
    }
    ncaa_check_results = []
    for category, line_amounts in illinois_ncaa.items():
        source_total = sum(line_amounts)
        amount_in_csv = int(dept[(illinois, category)]["amount_usd"])
        is_match = source_total == amount_in_csv
        ncaa_check_results.append((category, source_total, is_match))
        if not is_match:
            problems.append("Illinois original NCAA report amount differs: " + category)

    # Purdue FY2024 figures from the Extra Points Library page.
    # These are secondary-source figures, not an original NCAA PDF.
    # The line groupings follow Knight-Newhouse methodology.
    purdue_lines = {
        "Athletic Student Aid": {"20": 12840913},
        "Competition Guarantees - Expenses": {"21": 2391152},
        "Coaches Compensation": {"22": 23161768, "23": 136617, "41A": 0},
        "Non-Coaching Athletics Staff Compensation": {"24": 24152721, "25": 29572},
        "Total Coaching Severance": {"26": 69768},
        "Recruiting": {"27": 3218903},
        "Game Expenses and Travel": {"28": 8695061, "30": 4933450, "41": 0},
        "Facilities, Debt Service, and Equipment": {"29": 2520928, "34": 14525464, "35": 12979231, "36": 0},
        "Medical": {"37": 1970292},
        "Other Expenses": {"31": 2954291, "32": 0, "33": 297836, "38": 150110, "40": 12184172},
        "Student-Athlete Meals (Non-Travel)": {"39": 4079818},
        "Excess Transfers Back": {},
    }
    purdue_report_total = 131292067
    purdue_matches = 0
    for category, line_amounts in purdue_lines.items():
        if sum(line_amounts.values()) == int(dept[(purdue, category)]["amount_usd"]):
            purdue_matches += 1
        else:
            problems.append("Purdue NCAA report lines differ: " + category)
    purdue_line_total = sum(sum(v.values()) for v in purdue_lines.values())
    if purdue_line_total != purdue_report_total:
        problems.append("Purdue NCAA lines don't add up to the report's total expenses")
    facilities_lines = purdue_lines["Facilities, Debt Service, and Equipment"]

    # The twelve category amounts should add up to each school's FY2024 total.
    category_sums = {}
    for school in (illinois, purdue):
        category_sums[school] = sum(int(r["amount_usd"]) for (s, _), r in dept.items() if s == school)
    if category_sums[purdue] != purdue_report_total:
        problems.append("Purdue category sum differs from the report's total expenses")

    # Illinois FY2025 original NCAA agreed-upon procedures report, Exhibit I,
    # PDF page 21. Knight-Newhouse presents the corresponding NCAA categories.
    # Original: https://fightingillini.com/documents/download/2026/2/13/FY25_AUP_-_Final_6_30_25.pdf#page=21
    # Knight: https://knightnewhousedata.org/about-the-data
    illinois_2025_lines = {
        "Facilities, Debt Service, and Equipment": [2585157, 17770740, 15533515, 7954285, 0],
        "Coaches Compensation": [35517131, 0, 911087, 697275],
    }
    il_2025_published_categories = {
        "Facilities, Debt Service, and Equipment": 43843697,
        "Coaches Compensation": 37125493,
    }
    for category, amounts in illinois_2025_lines.items():
        if sum(amounts) != il_2025_published_categories[category]:
            problems.append("Illinois FY2025 original NCAA line arithmetic mismatch: " + category)

    # Compare the two Illinois FY2025 totals, but keep the reporting sources separate.
    il_2025 = {(r["school"], r["source"]): r for r in sample_2025}
    eada_il = il_2025[(illinois, "EADA")]
    knight_il = il_2025[(illinois, "Knight-Newhouse")]
    il_difference = int(knight_il["amount_usd"]) - int(eada_il["amount_usd"])
    if il_difference != 15247357:
        problems.append("Unexpected Illinois 2025 EADA/Knight total difference")

    football = [r for r in rows if r["analysis_subset"] == "football_total"]
    football_by_school = {}
    for r in football:
        football_by_school.setdefault(r["school"], {})[r["fiscal_year"]] = r["amount_usd"]
    complete_pairs = sum(bool(v.get("2023")) and bool(v.get("2024")) for v in football_by_school.values())

    lines = [
        f"Spending records: {len(rows)}",
        f"Different schools: {len({r['school'] for r in rows})}",
        "",
        "Data groups (some amounts overlap, so don't add these totals):",
        f"  FY2024 expense categories: {counts['department_categories']} rows, {subset_schools['department_categories']} schools",
        f"  FY2023-24 football totals: {counts['football_total']} rows, {subset_schools['football_total']} schools",
        f"  FY2020-25 coaching salaries: {counts['football_coaching_compensation']} rows, {subset_schools['football_coaching_compensation']} schools",
        f"  FY2025 department expenses: {counts['department_expense_totals_2025']} rows, {subset_schools['department_expense_totals_2025']} schools, two sources",
        "",
        f"Big Ten membership by reporting fiscal year: {membership_checked}/{len(rows)} rows match",
        "  FY2020-24: fourteen member schools; FY2025: eighteen (Oregon, UCLA, USC, Washington joined in August 2024)",
        "  Membership checks do not mean each sample includes every conference school.",
        "",
        f"Missing dollar amounts: {sum(not r['amount_usd'] for r in rows)}",
        f"EADA FY2025 amounts: {sum(bool(r['amount_usd']) for r in sample_2025 if r['source']=='EADA')}/18",
        f"Knight-Newhouse FY2025 amounts: {sum(bool(r['amount_usd']) for r in sample_2025 if r['source']=='Knight-Newhouse')}/18",
        f"Saved public-table transcription checks: {check_types['public_table']}",
        f"Coaching records matching saved public-chart comparisons: {coaching_matched}/36",
        f"Coaching entries still marked for source review: {pending}",
        "",
        "Illinois football coaching compensation (saved university report figures):",
        *coaching_notes,
        "",
        "Illinois FY2024 NCAA report arithmetic checks (saved figures):",
        *[f"  {cat}: NCAA sum {money(str(total))}; {'match' if matched else 'DIFFERENCE'}" for cat,total,matched in ncaa_check_results],
        "",
        "Purdue FY2024 NCAA report line checks (saved figures):",
        f"  Knight-Newhouse categories matching the NCAA lines: {purdue_matches}/12",
        f"  NCAA lines add up to {money(str(purdue_line_total))}; report total expenses {money(str(purdue_report_total))}",
        f"  Facilities: line 29 {money(str(facilities_lines['29']))}, line 34 {money(str(facilities_lines['34']))}, "
        f"line 35 {money(str(facilities_lines['35']))}, line 36 {money(str(facilities_lines['36']))}",
        f"  Third-party coaching pay (line 23): {money(str(purdue_lines['Coaches Compensation']['23']))}",
        f"  Illinois's 12 categories add up to {money(str(category_sums[illinois]))}",
        "  The Purdue lines come from the Extra Points Library page, not a PDF of the report.",
        "",
        "Interpretive columns:",
        f"  Rows with all five interpretive fields filled in: {sum(all(r.get(f, '').strip() for f in interpretive_fields) for r in rows)}/{len(rows)}",
        f"  EADA 2025 rows flagged in saved group notes as balanced: {sum('balanced report' in r['interpretive_limit'] for r in sample_2025)}/18",
        "  The balanced notes were not independently checked against revenue figures in this CSV.",
        "  These fields are my interpretations, not values reported by the sources.",
        "",
        "Illinois FY2025 original NCAA statement, Exhibit I (saved line figures):",
        *[f"  {cat}: NCAA line sum {money(str(sum(vals)))}; Knight-Newhouse {money(str(il_2025_published_categories[cat]))}"
          for cat, vals in illinois_2025_lines.items()],
        "  The original NCAA statement is for the year ended June 30, 2025.",
        "",
        "Illinois FY2025 department expenses, EADA versus Knight-Newhouse:",
        f"  EADA: {money(eada_il['amount_usd'])}",
        f"  Knight-Newhouse: {money(knight_il['amount_usd'])}",
        f"  Difference (Knight minus EADA): {money(str(il_difference))}",
        "  The difference alone does not tell me why the reports disagree.",
        "",
        "Selected FY2024 category comparisons:",
        *comparisons,
        f"  Schools with both FY2023 and FY2024 football amounts in this CSV: {complete_pairs}/13",
        "  Purdue's FY2024 football amount is N/A in the original saved table, though its public Knight profile shows $31,387,598.",
        "",
        f"Structure or saved-check issues: {len(problems)}",
        "The code checks saved figures and does not open live webpages.",
        f"Saved coaching chart matches: {coaching_matched} of {len(coaches)}. See ai-use-log.md for assistance details.",
        "Matching the public tables does not verify the universities' original NCAA reports.",
        "The original Illinois report checks and the Purdue secondary-source checks are explained in milestone2.md.",
    ]
    if problems:
        lines.extend("CHECK: " + p for p in problems)
    (FOLDER / "validation_output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    if problems:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
