"""Independent checks on the final dataset.

Run from the Vedant folder:  python3 code/check_dataset.py
This script re-reads the raw cached files and compares them with the CSV, so it does not
just trust the build script. Results are printed and saved to code/validation_output.txt.
A failed check raises an error. Passing checks do not prove the sources are right, only that
the CSV faithfully carries what the sources said on the retrieval date.
"""
import csv
import datetime as dt
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "data" / "source_cache"
lines = []


def say(msg):
    print(msg)
    lines.append(msg)


def check(name, ok, detail=""):
    say(("PASS  " if ok else "FAIL  ") + name + (f"  ({detail})" if detail else ""))
    if not ok:
        raise SystemExit("Validation failed: " + name)


rows = list(csv.DictReader(open(ROOT / "data" / "nfl_2025_draft_valuation_to_contract.csv", encoding="utf-8")))
checks = list(csv.DictReader(open(ROOT / "data" / "source_checks.csv", encoding="utf-8")))
on3 = {r["pick"]: r for r in json.load(open(CACHE / "on3_raw.json"))}
sp = {r["pick"]: r for r in json.load(open(CACHE / "spotrac_raw.json"))}
otc = {r["pick"]: r for r in json.load(open(CACHE / "overthecap_raw.json"))}

say("Dataset checks")
check("50 rows", len(rows) == 50, f"{len(rows)} rows")
picks = [int(r["overall_pick"]) for r in rows]
check("picks run 1 to 50 with no gaps or repeats", picks == list(range(1, 51)))
check("rounds are 1 or 2 and match pick ranges", all((int(r["round"]) == 1) == (int(r["overall_pick"]) <= 32) for r in rows))
check("every row has a player, position and college", all(r["player"] and r["position"] and r["college"] for r in rows))

say("")
say("Zero and blank rules")
money_cols = [c for c in rows[0] if c.endswith("_usd") and not c.startswith("diff_")]
zeros = [(r["overall_pick"], c) for r in rows for c in money_cols if r[c] not in ("",) and float(r[c]) == 0]
check("no dollar field holds a zero (missing must stay blank)", not zeros, str(zeros))
neg = [(r["overall_pick"], c) for r in rows for c in money_cols if r[c] not in ("",) and float(r[c]) < 0]
check("no negative dollar amounts in source fields", not neg, str(neg))
blank_on3 = [r["overall_pick"] for r in rows if r["on3_profile_valuation_usd"] == ""]
say(f"INFO  On3 profile valuation is blank for {len(blank_on3)} players: {', '.join(blank_on3)}")
check("contract fields are never blank", all(r[c] != "" for r in rows for c in
      ["spotrac_contract_total_usd", "spotrac_signing_bonus_usd", "spotrac_full_guarantee_usd", "otc_contract_total_usd", "otc_fully_guaranteed_usd"]))

say("")
say("Round trip against raw cache")
bad = []
for r in rows:
    p = int(r["overall_pick"])
    if (on3[p].get("valuation") is None) != (r["on3_profile_valuation_usd"] == ""):
        bad.append((p, "on3 valuation blank mismatch"))
    elif on3[p].get("valuation") is not None and int(r["on3_profile_valuation_usd"]) != on3[p]["valuation"]:
        bad.append((p, "on3 valuation"))
    if int(r["spotrac_contract_total_usd"]) != sp[p]["total_value"]:
        bad.append((p, "spotrac total"))
    if int(r["spotrac_signing_bonus_usd"]) != sp[p]["signing_bonus"]:
        bad.append((p, "spotrac bonus"))
    if int(r["spotrac_full_guarantee_usd"]) != sp[p]["full_guarantee"]:
        bad.append((p, "spotrac guarantee"))
    if int(r["otc_contract_total_usd"]) != otc[p]["contract_value"]:
        bad.append((p, "otc total"))
    if int(r["otc_fully_guaranteed_usd"]) != otc[p]["fully_guaranteed"]:
        bad.append((p, "otc guarantee"))
    if int(r["spotrac_career_earnings_usd"]) != sp[p]["career_earnings"]:
        bad.append((p, "spotrac career earnings"))
    if int(r["otc_cash_earned_to_date_usd"]) != otc[p]["hist"]["earned"]:
        bad.append((p, "otc earned"))
check("every CSV value equals the raw cached value", not bad, str(bad))

say("")
say("Difference columns recomputed")
bad = []
for r in rows:
    if int(r["diff_contract_total_usd"]) != int(r["spotrac_contract_total_usd"]) - int(r["otc_contract_total_usd"]):
        bad.append((r["overall_pick"], "total"))
    if int(r["diff_signing_bonus_usd"]) != int(r["spotrac_signing_bonus_usd"]) - int(r["otc_prorated_bonus_sum_usd"]):
        bad.append((r["overall_pick"], "bonus"))
    if int(r["diff_guarantee_usd"]) != int(r["spotrac_full_guarantee_usd"]) - int(r["otc_fully_guaranteed_usd"]):
        bad.append((r["overall_pick"], "guarantee"))
check("difference columns equal Spotrac minus Over the Cap", not bad, str(bad))

say("")
say("Identity checks across sources")
check("Over the Cap draft position matches overall pick for all 50",
      all(otc[p]["entry_pick"] == p for p in range(1, 51)))


def norm(s):
    s = re.sub(r"\b(jr|sr|ii|iii|iv)\b", "", s.lower())
    return re.sub(r"[^a-z]", "", s)


mismatch = []
for r in rows:
    slug = re.sub(r"-\d+$", "", r["on3_profile_url"].split("/rivals/")[1].split("/")[0])
    a, b = norm(r["player"]), norm(slug)
    if not (a in b or b in a):
        mismatch.append(r["player"])
check("On3 profile slug matches the player name for all 50", not mismatch, str(mismatch))
known = {"Final", "Normal", "Private", "Pending"}
check("On3 status values are all in the known set", {r["on3_status"] for r in rows} <= known, str({r["on3_status"] for r in rows}))
statuses = {}
for r in rows:
    statuses[r["on3_status"]] = statuses.get(r["on3_status"], 0) + 1
say(f"INFO  On3 status counts: {statuses}")

say("")
say("Dates")
d = [dt.date.fromisoformat(r["on3_valuation_last_updated"]) for r in rows if r["on3_valuation_last_updated"]]
check("every On3 last updated date is before the draft start", all(x < dt.date(2025, 4, 24) for x in d), f"latest {max(d)}")
check("retrieval dates are 2026-12-11", all(r[c] == "2026-12-11" for r in rows for c in ["on3_retrieved", "spotrac_retrieved", "otc_retrieved"]))

say("")
say("Field dictionary")
dictionary = [r["field"] for r in csv.DictReader(open(ROOT / "data" / "field_dictionary.csv", encoding="utf-8"))]
check("field dictionary covers every dataset column exactly", dictionary == list(rows[0].keys()),
      str(set(dictionary) ^ set(rows[0].keys())))

say("")
say("Source checks file")
check("182 source check rows", len(checks) == 182, str(len(checks)))
check("source check statuses are all labeled", all(c["status"] for c in checks))
by = {}
for c in checks:
    by[(c["field"], c["status"])] = by.get((c["field"], c["status"]), 0) + 1
for k in sorted(by):
    say(f"INFO  {k[0]}: {k[1]} = {by[k]}")

say("")
say("All checks passed.")
(ROOT / "code" / "validation_output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
