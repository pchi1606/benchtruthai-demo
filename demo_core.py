"""Core demo logic for the benchtruthai Streamlit demo.

Runs the shipped benchtruthai package on its own bundled data.
For one benchmark family, it scores the audited optima as
predictions on the public dev split, so the score shows the swing
between the shipped ground truth and the audited ground truth.
It also builds the revised composite table (core, disputed, and silent
integrality, where the text does not say whether the variables
must be whole numbers): every dev instance in the revised composite,
with the shipped optimum, the audited optimum, its audit stratum,
and the audit trail note. Disputed and silent integrality rows
are not confirmed
errors and are never labelled corrected.
"""

from benchtruthai import load_records, score_predictions

COMPOSITE_STRATA = {"core", "disputed_reading", "silent_integrality_unresolved"}


def family_demo(family):
    """Score one family dev split and build its composite table.

    Returns (summary_text, rows) where rows is a list of dicts
    with one row per revised composite instance in the dev split.
    """
    records = load_records(family=family, split="dev")
    predictions = {r.uid: r.audited_optimum for r in records}
    report = score_predictions(predictions)
    rows = []
    for r in records:
        if r.audit_stratum not in COMPOSITE_STRATA:
            continue
        rows.append(
            {
                "instance": r.uid,
                "shipped optimum": r.shipped_optimum,
                "audited optimum": r.audited_optimum,
                "audit stratum": r.audit_stratum,
                "error class": r.error_class,
                "root cause": r.root_cause_category,
                "audit trail": r.root_cause_note or "",
            }
        )
    return report.summary(), rows


def composite_outside_dev(family):
    """Composite instances of one family outside the dev split.

    Returns a list of (uid, audit_stratum) for composite instances
    in the test split, whose audited optima are withheld. The demo
    uses this to explain an empty dev table from the data itself,
    for any family, instead of naming one family in the page text.
    """
    records = load_records(family=family, split="test")
    return [
        (r.uid, r.audit_stratum)
        for r in records
        if r.audit_stratum in COMPOSITE_STRATA
    ]


def headline_counts():
    """Headline counts for the full bundled release.

    Returns (total, composite) where composite counts the revised
    composite strata: core confirmed errors, the disputed reading,
    and the silent integrality cases. On dataset v1.0.5 this is
    (109, 13): 5 core, 1 disputed, 7 silent integrality cases
    (integrality unstated in the text; unresolved, not
    confirmed errors). Specification gaps
    (21) and the withdrawn flag (1) are outside the composite.
    """
    records = load_records()
    flagged = sum(1 for r in records if r.audit_stratum in COMPOSITE_STRATA)
    return len(records), flagged


FAMILY_LABELS = (("nl4opt", "NL4Opt"), ("mamo", "MAMO"), ("industryor", "IndustryOR"))


def family_counts_line():
    """Family composite counts derived from the bundled records.

    The page renders this string instead of hard-coding counts, so
    the displayed family line cannot drift from the shipped data.
    """
    records = load_records()
    parts = []
    for family, label in FAMILY_LABELS:
        rows = [r for r in records if r.family == family]
        composite = sum(1 for r in rows if r.audit_stratum in COMPOSITE_STRATA)
        confirmed = sum(1 for r in rows if r.verdict == "material_error")
        parts.append(
            f"{label} {composite} of {len(rows)} composite, "
            f"{confirmed} confirmed errors"
        )
    return "Family composite counts: " + "; ".join(parts) + "."
