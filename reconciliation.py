#!/usr/bin/env python3
"""
November 2026 milk collection reconciliation.

Run:
    python reconciliation.py

Required input files in a data/ subfolder:
    data/centre_shift_summaries_nov2026.csv
    data/plant_dock_receipts_nov2026.csv
    data/reconciliation_template.csv

Outputs:
    reconciliation.csv
    exception_log.csv

Dependency:
    pip install pandas

The S2 scale factor is an observational estimate documented in the
management memo. It is deliberately kept as a named constant so the
recorded and adjusted plant weights remain separately visible.
"""

from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
CENTRE_FILE = DATA_DIR / "centre_shift_summaries_nov2026.csv"
PLANT_FILE = DATA_DIR / "plant_dock_receipts_nov2026.csv"
TEMPLATE_FILE = DATA_DIR / "reconciliation_template.csv"

OUTPUT_FILE = BASE_DIR / "reconciliation.csv"
EXCEPTION_FILE = BASE_DIR / "exception_log.csv"

REPORT_START = pd.Timestamp("2026-11-01")
REPORT_END = pd.Timestamp("2026-11-30")
S2_CUTOFF = pd.Timestamp("2026-11-20 14:00")
S2_ADJUSTMENT_FACTOR = 1.00792598
LITRES_TO_KG = 1.030

DIVERTED_CENTRE = "C13"
DIVERTED_DATE = pd.Timestamp("2026-11-22")
DIVERTED_SHIFT = "E"
DIVERTED_LITRES = 1449.0


def assign_collection_shift(received_at):
    """Map plant receipt timestamp to its collection date and shift."""
    timestamp = pd.Timestamp(received_at)
    time_value = timestamp.time()

    # Morning: 06:00–13:59 on the same date.
    if 6 <= timestamp.hour < 14:
        return timestamp.normalize(), "M"

    # Evening: 18:00–23:59 on the same date.
    if timestamp.hour >= 18:
        return timestamp.normalize(), "E"

    # 00:00–02:59 belongs to the previous date's evening shift.
    if timestamp.hour < 3:
        return timestamp.normalize() - pd.Timedelta(days=1), "E"

    raise ValueError(
        f"Receipt at {timestamp} is outside the defined collection windows."
    )


def status_for(kg_variance, fat_variance, snf_variance):
    """Apply the worst of the three monthly status results."""
    if kg_variance < -1.0 or kg_variance > 0.5:
        return "INVESTIGATE"
    if abs(fat_variance) > 2.0 or abs(snf_variance) > 2.0:
        return "INVESTIGATE"

    kg_check = (-1.0 <= kg_variance < -0.5) or (0.2 < kg_variance <= 0.5)
    solids_check = (
        1.0 < abs(fat_variance) <= 2.0
        or 1.0 < abs(snf_variance) <= 2.0
    )
    if kg_check or solids_check:
        return "CHECK"
    return "OK"


def safe_variance(numerator, denominator):
    if denominator == 0:
        return 0.0
    return (numerator - denominator) / denominator * 100.0


def main():
    centre = pd.read_csv(CENTRE_FILE)
    plant = pd.read_csv(PLANT_FILE)
    template = pd.read_csv(TEMPLATE_FILE)

    required_centre = {
        "upload_id", "uploaded_at", "centre_code", "collection_date",
        "shift", "litres", "fat_pct", "snf_pct", "source"
    }
    required_plant = {
        "receipt_no", "received_at", "centre_code", "dock_scale",
        "weight_kg", "fat_pct", "snf_pct", "rejected_kg"
    }
    if not required_centre.issubset(centre.columns):
        raise ValueError(f"Centre file is missing: {required_centre - set(centre.columns)}")
    if not required_plant.issubset(plant.columns):
        raise ValueError(f"Plant file is missing: {required_plant - set(plant.columns)}")

    # ---------------- Centre-side cleaning ----------------
    centre["uploaded_at"] = pd.to_datetime(centre["uploaded_at"])
    centre["collection_date"] = pd.to_datetime(centre["collection_date"])

    original_centre_rows = len(centre)
    centre = centre.sort_values("uploaded_at")
    centre = centre.drop_duplicates(
        subset=["centre_code", "collection_date", "shift"],
        keep="last"
    ).copy()
    duplicate_rows_removed = original_centre_rows - len(centre)

    # Remove C13's diverted evening shift from both sides of the variance.
    diverted_mask = (
        (centre["centre_code"] == DIVERTED_CENTRE)
        & (centre["collection_date"] == DIVERTED_DATE)
        & (centre["shift"] == DIVERTED_SHIFT)
    )
    centre = centre.loc[~diverted_mask].copy()

    # Ordinary AMCU entries are litres. C04 MANUAL entries are already kg.
    manual_mask = centre["source"].astype(str).str.upper().eq("MANUAL")
    centre["centre_litres_corrected"] = centre["litres"]
    centre.loc[manual_mask, "centre_litres_corrected"] = (
        centre.loc[manual_mask, "litres"] / LITRES_TO_KG
    )
    centre["centre_kg"] = centre["litres"] * LITRES_TO_KG
    centre.loc[manual_mask, "centre_kg"] = centre.loc[manual_mask, "litres"]

    centre["centre_fat_kg"] = centre["centre_kg"] * centre["fat_pct"] / 100.0
    centre["centre_snf_kg"] = centre["centre_kg"] * centre["snf_pct"] / 100.0

    centre_summary = centre.groupby("centre_code").agg(
        shifts_reconciled=("shift", "size"),
        centre_litres=("centre_litres_corrected", "sum"),
        centre_kg=("centre_kg", "sum"),
        centre_fat_kg=("centre_fat_kg", "sum"),
        centre_snf_kg=("centre_snf_kg", "sum"),
    )

    # ---------------- Plant-side cleaning ----------------
    plant["received_at"] = pd.to_datetime(plant["received_at"])
    mapped = plant["received_at"].apply(assign_collection_shift)
    plant["collection_date"] = pd.to_datetime(mapped.apply(lambda x: x[0]))
    plant["shift"] = mapped.apply(lambda x: x[1])

    # Only receipts for milk collected in November are in this reconciliation.
    plant = plant[
        (plant["collection_date"] >= REPORT_START)
        & (plant["collection_date"] <= REPORT_END)
    ].copy()

    plant_diverted_mask = (
        (plant["centre_code"] == DIVERTED_CENTRE)
        & (plant["collection_date"] == DIVERTED_DATE)
        & (plant["shift"] == DIVERTED_SHIFT)
    )
    plant = plant.loc[~plant_diverted_mask].copy()

    plant["plant_kg_adjusted_row"] = plant["weight_kg"]
    s2_mask = (
        (plant["dock_scale"].astype(str).str.upper() == "S2")
        & (plant["received_at"] < S2_CUTOFF)
    )
    plant.loc[s2_mask, "plant_kg_adjusted_row"] = (
        plant.loc[s2_mask, "weight_kg"] * S2_ADJUSTMENT_FACTOR
    )

    # Solids are calculated as kg, then summed. Apply the same estimated
    # S2 correction to solids carried by the affected scale readings.
    plant["plant_fat_kg_row"] = plant["weight_kg"] * plant["fat_pct"] / 100.0
    plant["plant_snf_kg_row"] = plant["weight_kg"] * plant["snf_pct"] / 100.0
    plant["plant_fat_adjusted_row"] = plant["plant_fat_kg_row"]
    plant["plant_snf_adjusted_row"] = plant["plant_snf_kg_row"]
    plant.loc[s2_mask, "plant_fat_adjusted_row"] *= S2_ADJUSTMENT_FACTOR
    plant.loc[s2_mask, "plant_snf_adjusted_row"] *= S2_ADJUSTMENT_FACTOR

    plant_summary = plant.groupby("centre_code").agg(
        plant_kg_recorded=("weight_kg", "sum"),
        plant_kg_adjusted=("plant_kg_adjusted_row", "sum"),
        plant_fat_kg=("plant_fat_adjusted_row", "sum"),
        plant_snf_kg=("plant_snf_adjusted_row", "sum"),
        rejected_kg=("rejected_kg", "sum"),
    )

    # ---------------- Centre-level reconciliation ----------------
    result = centre_summary.join(plant_summary, how="outer").fillna(0.0)

    # Use the template's centre list/order, not an arbitrary sort.
    centre_order = template["centre_code"].dropna().astype(str).tolist()
    centre_order = [code for code in centre_order if code.upper() != "TOTAL"]
    result = result.reindex(centre_order).fillna(0.0)

    result["kg_variance_pct_recorded"] = result.apply(
        lambda row: safe_variance(row["plant_kg_recorded"], row["centre_kg"]),
        axis=1
    )
    result["kg_variance_pct_adjusted"] = result.apply(
        lambda row: safe_variance(row["plant_kg_adjusted"], row["centre_kg"]),
        axis=1
    )
    result["fat_kg_variance_pct"] = result.apply(
        lambda row: safe_variance(row["plant_fat_kg"], row["centre_fat_kg"]),
        axis=1
    )
    result["snf_kg_variance_pct"] = result.apply(
        lambda row: safe_variance(row["plant_snf_kg"], row["centre_snf_kg"]),
        axis=1
    )

    causes = {
        "C04": "Six MANUAL entries were already kg; unit handling corrected.",
        "C07": "Duplicate/re-sync uploads removed; latest upload retained.",
        "C11": "R3 evening fat/SNF deficit after contractor change; investigate.",
        "C13": "22 Nov evening shift diverted; excluded from variance.",
    }
    result["status"] = result.apply(
        lambda row: status_for(
            row["kg_variance_pct_adjusted"],
            row["fat_kg_variance_pct"],
            row["snf_kg_variance_pct"]
        ),
        axis=1
    )
    result["likely_cause"] = [
        causes.get(code, "No material exception beyond normal handling variance.")
        for code in result.index
    ]

    output_columns = [
        "shifts_reconciled", "centre_litres", "centre_kg",
        "plant_kg_recorded", "kg_variance_pct_recorded",
        "plant_kg_adjusted", "kg_variance_pct_adjusted",
        "centre_fat_kg", "plant_fat_kg", "fat_kg_variance_pct",
        "centre_snf_kg", "plant_snf_kg", "snf_kg_variance_pct",
        "rejected_kg", "diverted_litres", "status", "likely_cause"
    ]

    result["diverted_litres"] = 0.0
    result.loc[DIVERTED_CENTRE, "diverted_litres"] = DIVERTED_LITRES

    # Add a TOTAL row using summed kg values, then recalculate percentages.
    total = result.select_dtypes(include="number").sum()
    total["kg_variance_pct_recorded"] = safe_variance(
        total["plant_kg_recorded"], total["centre_kg"]
    )
    total["kg_variance_pct_adjusted"] = safe_variance(
        total["plant_kg_adjusted"], total["centre_kg"]
    )
    total["fat_kg_variance_pct"] = safe_variance(
        total["plant_fat_kg"], total["centre_fat_kg"]
    )
    total["snf_kg_variance_pct"] = safe_variance(
        total["plant_snf_kg"], total["centre_snf_kg"]
    )
    total["status"] = status_for(
        total["kg_variance_pct_adjusted"],
        total["fat_kg_variance_pct"],
        total["snf_kg_variance_pct"]
    )
    total["likely_cause"] = "Combined monthly result; see exception log."
    result.loc["TOTAL"] = total

    result = result.reset_index(names="centre_code")
    result = result[["centre_code"] + output_columns]
    result.to_csv(OUTPUT_FILE, index=False, float_format="%.6f")

    # ---------------- Exception log ----------------
    exceptions = [
        ["EX01", "Centre uploads", "Duplicate/re-sync centre summaries; latest uploaded_at retained.",
         duplicate_rows_removed, "Superseded duplicate rows excluded from centre totals."],
        ["EX02", "C04 manual units", "Manual register values were measured in kg, not litres.",
         int(manual_mask.sum()), "Used the entered kg directly; did not multiply by 1.030."],
        ["EX03", "Plant timing", "Three receipts at the start of November belong to 31 Oct; three after midnight on 1 Dec belong to 30 Nov evening.",
         6, "Assigned by collection-shift window; October receipts excluded and November receipts included."],
        ["EX04", "C02 split deliveries", "Multiple vehicle receipts were recorded for the same morning shift.",
         10,
         "Summed 10 receipts across 5 morning shifts by centre, date and shift."],
        ["EX05", "C13 diversion", "C13 evening collection on 22 Nov was sold to a local khoa maker.",
         1, "Excluded 1,449 litres from both sides of variance; reported separately."],
        ["EX06", "S2 dock scale", "S2 readings before 20 Nov 14:00 were estimated to be low.",
         int(s2_mask.sum()), f"Applied estimated factor {S2_ADJUSTMENT_FACTOR:.8f}; recorded and adjusted weights retained."],
        ["EX07", "C11 solids", "C11 evening shifts from 12 Nov show a material fat/SNF deficit after the R3 contractor change.",
         19, "Flagged C11 as INVESTIGATE; review sampling, handling and route records."],
    ]
    exception_df = pd.DataFrame(
        exceptions,
        columns=["exception_id", "area", "issue", "rows_affected", "treatment"]
    )
    exception_df.to_csv(EXCEPTION_FILE, index=False)

    print(f"Created: {OUTPUT_FILE.name}")
    print(f"Created: {EXCEPTION_FILE.name}")
    print(f"Centre rows retained: {len(centre)}")
    print(f"Plant receipts included: {len(plant)}")
    print(f"S2 receipts adjusted: {int(s2_mask.sum())}")
    print(
        "Adjusted total variance: "
        f"{result.loc[result.centre_code == 'TOTAL', 'kg_variance_pct_adjusted'].iloc[0]:.4f}%"
    )


if __name__ == "__main__":
    main()
