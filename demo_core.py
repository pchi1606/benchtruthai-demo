"""Core demo logic for the benchtruthai Streamlit demo.

Runs the shipped benchtruthai package on its own bundled data.
For one benchmark family, it scores the audited optima as
predictions on the public dev split, so the score shows the swing
between the shipped ground truth and the audited ground truth.
It also builds the corrected answers table: every dev instance
whose shipped answer the audit found materially wrong, with the
shipped optimum, the audited optimum, and the audit trail.
"""

from benchtruthai import load_records, score_predictions


def family_demo(family):
    """Score one family dev split and build its corrected table.

    Returns (summary_text, rows) where rows is a list of dicts
    with one row per corrected instance.
    """
    records = load_records(family=family, split="dev")
    predictions = {r.uid: r.audited_optimum for r in records}
    report = score_predictions(predictions)
    rows = []
    for r in records:
        if r.verdict != "material_error":
            continue
        rows.append(
            {
                "instance": r.uid,
                "shipped optimum": r.shipped_optimum,
                "audited optimum": r.audited_optimum,
                "error class": r.error_class,
                "root cause": r.root_cause_category,
            }
        )
    return report.summary(), rows


def headline_counts():
    """Headline counts for the full bundled release."""
    records = load_records()
    wrong = sum(1 for r in records if r.verdict == "material_error")
    return len(records), wrong
