"""Build the final dataset from the cached raw source files.

Run from the Vedant folder:  python3 code/build_dataset.py

Inputs (all in data/source_cache/):
  wikipedia_2025_draft_picks_1_to_100.csv  base cohort (pick, player, position, college)
  on3_raw.json        On3 profile NIL fields plus the On3 draft page value (picks 1 to 32 only)
  spotrac_raw.json    Spotrac contract panel fields, parsed from each player page
  spotrac_urls.json   Spotrac player page URLs
  overthecap_raw.json Over the Cap contract fields, parsed from each player page

Outputs:
  data/nfl_2025_draft_valuation_to_contract.csv   one row per player, picks 1 to 50
  data/source_checks.csv                          one row per player per compared field

Rule used everywhere: a missing value stays blank. It is never replaced with zero.
"""
import csv
import datetime as dt
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "data" / "source_cache"
DRAFT_START = dt.date(2025, 4, 24)   # first day of the 2025 NFL Draft
TOLERANCE = 100                      # dollars; differences at or under this are called rounding level


def load(name):
    with open(CACHE / name, encoding="utf-8") as f:
        return json.load(f)


def date_from_unix(ts):
    if ts in (None, ""):
        return ""
    return dt.datetime.fromtimestamp(ts, dt.timezone.utc).date().isoformat()


def date_from_iso(s):
    return s[:10] if s else ""


def blank(v):
    return "" if v is None else v


def main():
    with open(CACHE / "wikipedia_2025_draft_picks_1_to_100.csv", encoding="utf-8", newline="") as f:
        base = {int(r["overall_pick"]): r for r in csv.DictReader(f)}
    on3 = {r["pick"]: r for r in load("on3_raw.json")}
    sp = {r["pick"]: r for r in load("spotrac_raw.json")}
    sp_url = {r["pick"]: r["href"] for r in load("spotrac_urls.json")}
    otc = {r["pick"]: r for r in load("overthecap_raw.json")}

    rows, checks = [], []
    for p in range(1, 51):
        b, o, s, c = base[p], on3[p], sp[p], otc[p]
        hist = c.get("hist") or {}
        href = c.get("href") or ""
        otc_url = href if href.startswith("http") else "https://overthecap.com" + href

        # On3 draft page status keeps "not collected" separate from "page showed no value"
        if p <= 32:
            dp = o.get("draft_page_nil")
            dp_status = "value shown" if dp is not None else "no value shown"
        else:
            dp = None
            dp_status = "not collected"

        row = {
            "overall_pick": p,
            "round": b["round"],
            "player": b["player"],
            "position": b["position"],
            "college": b["college"],
            "team_spotrac": blank(s.get("team")),
            "on3_profile_url": f"https://www.on3.com/rivals/{o['slug']}/nil/",
            "on3_status": o.get("status") or "",
            "on3_profile_valuation_usd": blank(o.get("valuation")),
            "on3_draft_page_valuation_usd": blank(dp),
            "on3_draft_page_status": dp_status,
            "on3_valuation_last_updated": date_from_unix(o.get("last_updated")),
            "on3_followers": blank(o.get("followers")),
            "on3_nil100_rank": blank(o.get("nil100_rank")),
            "spotrac_name": s["name"],
            "spotrac_url": sp_url[p],
            "spotrac_contract_total_usd": s["total_value"],
            "spotrac_signing_bonus_usd": s["signing_bonus"],
            "spotrac_full_guarantee_usd": s["full_guarantee"],
            "spotrac_career_earnings_usd": s["career_earnings"],
            "otc_name": c["name"],
            "otc_url": otc_url,
            "otc_contract_total_usd": c["contract_value"],
            "otc_prorated_bonus_sum_usd": blank(c.get("signing_bonus_sum")),
            "otc_fully_guaranteed_usd": c["fully_guaranteed"],
            "otc_cash_earned_to_date_usd": blank(hist.get("earned")),
            "on3_retrieved": date_from_iso(o.get("retrieved")),
            "spotrac_retrieved": date_from_iso(s.get("retrieved")),
            "otc_retrieved": date_from_iso(c.get("retrieved")),
        }

        # differences, Spotrac minus Over the Cap
        d_total = row["spotrac_contract_total_usd"] - row["otc_contract_total_usd"]
        d_bonus = row["spotrac_signing_bonus_usd"] - row["otc_prorated_bonus_sum_usd"]
        d_guar = row["spotrac_full_guarantee_usd"] - row["otc_fully_guaranteed_usd"]
        row["diff_contract_total_usd"] = d_total
        row["diff_signing_bonus_usd"] = d_bonus
        row["diff_guarantee_usd"] = d_guar

        # audit flags, semicolon separated
        flags = []
        if row["on3_profile_valuation_usd"] == "" and row["on3_draft_page_valuation_usd"] != "":
            flags.append("on3_value_on_draft_page_only")
        if row["on3_profile_valuation_usd"] == "" and row["on3_draft_page_valuation_usd"] == "":
            flags.append("on3_no_valuation_found")
        if row["on3_status"] == "Pending":
            flags.append("on3_status_pending")
        if abs(d_total) > TOLERANCE:
            flags.append("contract_total_differs")
        if abs(d_bonus) > TOLERANCE:
            flags.append("signing_bonus_differs")
        if abs(d_guar) > TOLERANCE:
            flags.append("guarantee_differs")
        if b["player"].lower().replace(".", "").replace(" ", "") != s["name"].lower().replace(".", "").replace(" ", ""):
            flags.append("name_differs_from_wikipedia")
        row["audit_flags"] = ";".join(flags)
        rows.append(row)

        def add(field, a_src, a, b_src, b_val, status=None):
            diff = "" if (a == "" or b_val == "" or a is None or b_val is None) else a - b_val
            if status is None:
                if diff == "":
                    status = "one side missing"
                elif abs(diff) <= TOLERANCE:
                    status = "match within rounding"
                else:
                    status = "differs"
            checks.append({
                "overall_pick": p, "player": b["player"], "field": field,
                "source_a": a_src, "value_a": a, "source_b": b_src, "value_b": b_val,
                "difference_a_minus_b": diff, "status": status,
            })

        add("contract_total_usd", "spotrac", row["spotrac_contract_total_usd"], "overthecap", row["otc_contract_total_usd"])
        add("signing_bonus_usd", "spotrac", row["spotrac_signing_bonus_usd"], "overthecap", row["otc_prorated_bonus_sum_usd"])
        add("guarantee_usd", "spotrac", row["spotrac_full_guarantee_usd"], "overthecap", row["otc_fully_guaranteed_usd"])
        if p <= 32:
            va, vb = row["on3_profile_valuation_usd"], row["on3_draft_page_valuation_usd"]
            if va == "" and vb != "":
                st = "profile missing, draft page has value"
            elif va != "" and vb == "":
                st = "draft page missing, profile has value"
            elif va == "" and vb == "":
                st = "both missing"
            else:
                st = None
            add("on3_valuation_usd", "on3_profile", va, "on3_draft_page", vb, st)

    out_cols = list(rows[0].keys())
    with open(ROOT / "data" / "nfl_2025_draft_valuation_to_contract.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=out_cols)
        w.writeheader()
        w.writerows(rows)
    with open(ROOT / "data" / "source_checks.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(checks[0].keys()))
        w.writeheader()
        w.writerows(checks)
    print(f"wrote {len(rows)} dataset rows and {len(checks)} source check rows")


if __name__ == "__main__":
    main()
