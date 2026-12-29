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


def _stratum_count(rows, stratum):
    """Count rows in one audit stratum."""
    return sum(1 for r in rows if r.audit_stratum == stratum)


def family_counts_line():
    """Family counts derived from the bundled records, by stratum.

    The page renders this string instead of fixing counts in code, so
    the displayed family line cannot drift from the shipped data.
    Every count comes from audit_stratum, never from verdict: a
    specification gap is not a confirmed error, and the disputed
    and silent integrality rows are not confirmed errors either.
    On benchtruthai 0.1.5 (dataset v1.0.5) this reads: NL4Opt 11
    of 40 composite (4 core, 7 silent integrality); MAMO 1 of 35
    composite (1 core); IndustryOR 1 of 34 composite (1 disputed,
    0 confirmed errors, 6 specification gaps, 1 withdrawn, 26
    held up). Composite 13 of 109 (5 core, 1 disputed, 7 silent
    integrality), with 21 specification gaps and 1 withdrawn
    outside it; strict-text count 35, not confirmed errors.
    """
    records = load_records()
    parts = []
    for family, label in FAMILY_LABELS:
        rows = [r for r in records if r.family == family]
        composite = sum(1 for r in rows if r.audit_stratum in COMPOSITE_STRATA)
        core = _stratum_count(rows, "core")
        parts.append(
            f"{label} {composite} of {len(rows)} composite "
            f"({core} core confirmed error{'s' if core != 1 else ''}, "
            f"{_stratum_count(rows, 'disputed_reading')} disputed, "
            f"{_stratum_count(rows, 'silent_integrality_unresolved')} "
            "silent integrality; "
            f"{_stratum_count(rows, 'specification_gap_confirmed')} "
            "specification gaps, "
            f"{_stratum_count(rows, 'withdrawn')} withdrawn, "
            f"{_stratum_count(rows, 'held_up')} held up)"
        )
    composite = sum(1 for r in records if r.audit_stratum in COMPOSITE_STRATA)
    gaps = _stratum_count(records, "specification_gap_confirmed")
    withdrawn = _stratum_count(records, "withdrawn")
    return (
        "Family composite counts: "
        + "; ".join(parts)
        + f". Composite {composite} of {len(records)} "
        f"({_stratum_count(records, 'core')} core confirmed errors, "
        f"{_stratum_count(records, 'disputed_reading')} disputed, "
        f"{_stratum_count(records, 'silent_integrality_unresolved')} "
        "silent integrality), with "
        f"{gaps} specification gaps and {withdrawn} withdrawn "
        "outside the composite; strict-text count "
        f"{composite + gaps + withdrawn} is not a count of "
        "confirmed errors."
    )
