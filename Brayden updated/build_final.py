"""Build the final Big Ten dataset and audit CSVs from the included snapshots."""
import argparse
import csv
import io
import json
from collections import Counter
from html.parser import HTMLParser

from collect_big_ten import BASE, METRICS, SCHOOLS, ChartParser, dollars, eada_values, knight_values, plain

PIE = "charts-institution-revenues"
MEASURES = {
    "team_allocated_revenue": ("12", ("Total Revenues Men's, Women's and Coed Teams", "Total Revenues Men's and Women's Teams")),
    "unallocated_revenue": ("13", ("Not Allocated by Sex/Sport",)),
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_csv(name):
    with (BASE / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def snapshot(source, unit, url):
    record = json.loads((BASE / "source_cache" / f"{source}_{unit}.json").read_text(encoding="utf-8"))
    require(record["url"] == url, f"Wrong snapshot URL for {unit} ({source})")
    return record


def component_rows(raw, screen_name):
    screens = [s for g in raw["Groups"] for s in g["Screens"] if s["ScreenName"] == screen_name]
    require(len(screens) == 1, f"Expected one {screen_name} screen")
    return [[plain(c["Html"]) for c in r["Cells"]] for r in screens[0]["Rows"]]


class ChartSettings(HTMLParser):
    """Capture the date and inflation selection of the revenue breakdown."""
    def __init__(self):
        super().__init__()
        self.active = self.year = False
        self.years = []
        self.adjusted = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "form":
            self.active = attrs.get("id") == f"views-exposed-form-{PIE}"
        if self.active and tag == "select":
            self.year = attrs.get("name") == "year"
        if self.active and self.year and tag == "option" and "selected" in attrs:
            self.years.append(attrs["value"])
        if self.active and tag == "input" and attrs.get("name") == "adjust_inflation":
            self.adjusted.append("checked" in attrs)

    def handle_endtag(self, tag):
        if tag == "select":
            self.year = False
        if tag == "form":
            self.active = False


def build():
    initial = read_csv("big_ten_2024_25.csv")
    original = {(r["school"], r["measure"]): r for r in initial}
    expected = {(s, m) for s, _, _ in SCHOOLS for m in METRICS}
    require(len(initial) == len(expected) and original.keys() == expected, "Initial CSV keys differ")
    records, slices = [], []
    for school, unit, profile in SCHOOLS:
        e = snapshot("eada", unit, f"https://ope.ed.gov/athletics/api/institution/{unit}")
        k = snapshot("knight", unit, f"https://knightnewhousedata.org/fbs/{profile}")
        ev, header, es = eada_values(e, unit)
        kv, ks = knight_values(k)
        require(es == ks == "ok", f"{school}: wrong input period or institution")
        profiles = ChartParser()
        profiles.feed(k["body"])
        charts = profiles.charts
        require(not any("football" in x and "revenue" in x for x in charts), f"{school}: review new chart")
        has_finance = any(chart in charts for _, _, chart in METRICS.values() if chart)
        if PIE in charts:
            settings = ChartSettings()
            settings.feed(k["body"])
            chart = charts[PIE]
            require(settings.years == ["2025"] and settings.adjusted == [False], f"{school}: wrong pie settings")
            require(len(chart["series"]) == 1, f"{school}: unexpected chart series")
            parts = chart["series"][0]["data"]
            require(len({label for label, _ in parts}) == len(parts), f"{school}: repeated pie category")
            for label, value in parts:
                require(type(value) is int, f"{school}: expected whole dollars")
                slices.append(dict(school=school, knight_year="2025", source_category=label, amount_usd=value,
                                   chart_id=PIE, url=k["url"], retrieved_at=k["retrieved_at"]))
        raw = json.loads(e["body"])
        summary = component_rows(raw, "Revenues & Expenses Summary")
        team_rows = component_rows(raw, "Total Revenues by Team")
        fields = dict(METRICS)
        for measure, (line, labels) in MEASURES.items():
            match = [r for r in summary if r[0] == line]
            require(len(match) == 1, f"{school}: missing or ambiguous summary line {line}")
            row = match[0]
            value = dollars(row[-1])
            # Prefer the subtotal that includes coed teams, where reported.
            label = next(label for label in labels if any(r[0] == label for r in team_rows))
            require(value is not None and [dollars(r[-1]) for r in team_rows if r[0] == label] == [value],
                    f"{school}: {measure} disagrees across EADA screens")
            ev[measure] = value
            fields[measure] = ("Revenues & Expenses Summary", row[1], None)
        require(sum(ev[m] for m in MEASURES) == ev["total_athletic_revenue"], f"{school}: revenue does not sum")
        for measure, (screen, field, chart) in fields.items():
            e_value, k_value = ev[measure], kv.get(measure)
            if measure in METRICS:
                old = original[school, measure]
                for value, column in ((e_value, "eada_amount_usd"), (k_value, "knight_amount_usd")):
                    require(old[column] == ("" if value is None else str(value)), f"{school}: initial amount changed")
            status = "reported"
            if k_value is None:
                if not has_finance:
                    status = "athletics_finance_charts_absent"
                elif measure in MEASURES:
                    status = "no_equivalent_on_profile"
                elif measure == "football_revenue":
                    status = "football_revenue_chart_absent"
                else:
                    status = "requested_value_unavailable"
            paired = k_value is not None and e_value is not None
            records.append(dict(school=school, unit_id=unit, reporting_year="2024-25", measure=measure,
                                eada_amount_usd=e_value, knight_amount_usd=k_value,
                                knight_minus_eada_usd=k_value-e_value if paired else None,
                                comparison_status="comparable_with_caution" if paired else "not_comparable",
                                eada_status="reported" if e_value is not None else "field_unavailable",
                                knight_status=status, eada_period_start=header["ReportingYearStart"][:10],
                                eada_period_end=header["ReportingYearEnd"][:10], eada_survey_year=header["SurveyYear"],
                                knight_year="2025", eada_screen=screen, eada_field=field, knight_chart_id=chart,
                                knight_chart_title=charts.get(chart, {}).get("title", {}).get("text", ""),
                                eada_url=e["url"], knight_url=k["url"], eada_retrieved_at=e["retrieved_at"],
                                knight_retrieved_at=k["retrieved_at"]))
    return records, slices


def filing_outcomes(records):
    by_key = {(r["school"], r["measure"]): r for r in records}
    outcomes = Counter()
    for row in read_csv("filing_checks.csv"):
        value = by_key[row["school"], row["measure"]][row["target"] + "_amount_usd"]
        if value is None:
            outcome = "profile_blank"
        else:
            outcome = "match" if value == int(row["document_amount_usd"]) else "different"
        require(outcome == row["outcome"], f"Filing comparison differs: {row['school']}, {row['measure']}")
        outcomes[outcome] += 1
    return outcomes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare files without rewriting them")
    args = parser.parse_args()
    records, slices = build()
    outcomes = filing_outcomes(records)
    for name, rows in (("big_ten_finance_final.csv", records), ("knight_revenue_sources.csv", slices)):
        stream = io.StringIO(newline="")
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
        body = stream.getvalue().encode("utf-8")
        if args.check:
            require((BASE / name).read_bytes() == body, f"{name} differs from the rebuild")
        else:
            (BASE / name).write_bytes(body)
    print(f"{len(records)} custom records and {len(slices)} revenue category records")
    print(f"Filing comparisons: {dict(outcomes)}")


if __name__ == "__main__":
    main()
