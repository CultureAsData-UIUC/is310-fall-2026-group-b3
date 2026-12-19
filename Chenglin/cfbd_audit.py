from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent
DATA_FILE = BASE / "guarantee_games.csv"
OUTPUT_FILE = BASE / "cfbd_schema_audit.csv"

FIELD_MAP = [
    ("season", "Football season", "season", "direct", "Direct season-year equivalent."),
    ("game_date", "Date the game was played", "startDate", "direct", "Date is represented inside CFBD's start timestamp."),
    ("home_team", "Hosting institution", "homeTeam", "direct", "Direct team-name equivalent."),
    ("away_team", "Visiting institution", "awayTeam", "direct", "Direct team-name equivalent."),
    ("home_level", "Home subdivision classification", "homeClassification", "direct", "Direct classification equivalent."),
    ("away_level", "Away subdivision classification", "awayClassification", "direct", "Direct classification equivalent."),
    ("location", "City and state of game", "venue", "partial", "CFBD stores venue name; not the same representation as city/state."),
    ("home_score", "Home final points", "homePoints", "direct", "Direct final-score equivalent."),
    ("away_score", "Away final points", "awayPoints", "direct", "Direct final-score equivalent."),
    ("score_difference", "Absolute final-score margin", "homePoints + awayPoints", "derived", "Derivable from final points."),
    ("contract_amount_usd", "Contract-based amount", "", "absent", "No guarantee-payment contract amount field."),
    ("reported_amount_usd", "Reported payout amount", "", "absent", "No reported guarantee-payment field."),
    ("actual_payment_evidence", "Evidence money was transferred", "", "absent", "No completed-transfer evidence field."),
    ("payment_status", "Type/status of financial evidence", "", "absent", "No guarantee-payment evidence-status field."),
    ("contract_date", "Contract execution date", "", "absent", "No guarantee contract-date field."),
    ("cancellation_terms", "Cancellation language", "", "absent", "No guarantee-contract terms field."),
    ("payout_source_type", "Type of payout source", "", "absent", "No payout-provenance field."),
    ("payout_source_url", "Payout source URL", "", "absent", "No payout-source URL field."),
    ("game_source_url", "Game verification URL", "", "absent", "No custom provenance URL field."),
    ("notes", "Contextual notes", "notes", "partial", "CFBD notes are not payout-provenance notes."),
    ("uncertainty_notes", "Unresolved evidence limits", "", "absent", "No dedicated financial uncertainty field."),
]

def main():
    df = pd.read_csv(DATA_FILE)
    audit = pd.DataFrame(
        FIELD_MAP,
        columns=["custom_field", "custom_meaning", "cfbd_equivalent", "relationship", "audit_note"],
    )
    audit.to_csv(OUTPUT_FILE, index=False)

    print(f"Custom dataset records: {len(df)}")
    print(f"Reported payout amounts: {df['reported_amount_usd'].notna().sum()}")
    print(f"Contract-based amounts: {df['contract_amount_usd'].notna().sum()}")
    print(f"Actual-payment evidence: {df['actual_payment_evidence'].notna().sum()}")
    print()
    print("CFBD schema relationship counts:")
    print(audit["relationship"].value_counts().to_string())
    print()
    print("Important interpretation:")
    print("The audit compares the custom schema with the documented CFBD Games schema.")
    print("It does not claim that a missing payout field is an API error; it shows that")
    print("the Games schema is designed primarily around sporting-event metadata.")

if __name__ == "__main__":
    main()
