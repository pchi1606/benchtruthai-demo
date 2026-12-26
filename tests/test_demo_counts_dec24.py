"""Dec 24, 2026 count gate, updated Dec 25, 2026 reclassification for the benchtruthai demo.

Run in the demo repo against the shipped benchtruthai 0.1.5
package (dataset v1.0.5) after a clean rebuild. Composite is
13 of 109 (5 core, 1 disputed, 7 silent integrality cases,
where the text does not say whether the variables must be
whole numbers); IndustryOR has
0 confirmed errors. Historical 18 of 109 / 6 of 34 figures are
superseded and must not appear as current claims in the demo.
"""

import pathlib

from benchtruthai import load_records

from demo_core import (
    COMPOSITE_STRATA,
    composite_outside_dev,
    family_counts_line,
    family_demo,
    headline_counts,
)

DEMO_DIR = pathlib.Path(__file__).resolve().parents[1]


def test_headline_counts_composite_13_of_109():
    assert headline_counts() == (109, 13)


def test_composite_strata_breakdown():
    records = load_records()
    strata = [r.audit_stratum for r in records]
    assert strata.count("core") == 5
    assert strata.count("disputed_reading") == 1
    assert strata.count("silent_integrality_unresolved") == 7
    assert strata.count("specification_gap_confirmed") == 21
    assert strata.count("withdrawn") == 1
    assert strata.count("held_up") == 74
    assert sum(1 for s in strata if s in COMPOSITE_STRATA) == 13


def test_industryor_zero_confirmed():
    records = [r for r in load_records() if r.family == "industryor"]
    assert len(records) == 34
    assert sum(1 for r in records if r.verdict == "material_error") == 0
    disputed = [r for r in records if r.audit_stratum == "disputed_reading"]
    assert [r.uid for r in disputed] == ["industryor-23"]
    assert sum(1 for r in records if r.verdict == "specification_gap") == 6
    assert sum(1 for r in records if r.verdict == "withdrawn") == 1
    assert sum(1 for r in records if r.verdict == "clean") == 26


def test_family_breakdown():
    records = load_records()
    for family, total, composite in (
        ("nl4opt", 40, 11),
        ("mamo", 35, 1),
        ("industryor", 34, 1),
    ):
        rows = [r for r in records if r.family == family]
        assert len(rows) == total
        assert sum(1 for r in rows if r.audit_stratum in COMPOSITE_STRATA) == composite


def test_dev_split_rows_per_family():
    # Exact dev-split composite rows, so an empty or shifted table
    # cannot pass vacuously.
    expected = {
        "nl4opt": [
            ("nl4opt-prob_26", "core"),
            ("nl4opt-prob_40", "silent_integrality_unresolved"),
            ("nl4opt-prob_45", "core"),
            ("nl4opt-prob_47", "silent_integrality_unresolved"),
            ("nl4opt-prob_3", "silent_integrality_unresolved"),
            ("nl4opt-prob_9", "core"),
            ("nl4opt-prob_19", "silent_integrality_unresolved"),
            ("nl4opt-prob_24", "silent_integrality_unresolved"),
        ],
        "mamo": [("mamo-easy-3", "core")],
        "industryor": [],
    }
    for family, want in expected.items():
        _summary, rows = family_demo(family)
        got = [(r["instance"], r["audit stratum"]) for r in rows]
        # Order independent: record order in the data file is not
        # part of the contract, the exact set of rows is.
        assert sorted(got) == sorted(want), family
        assert len(got) == len(set(got)), family
        for row in rows:
            assert row["audit stratum"] in COMPOSITE_STRATA
            # material_error is a verdict, not an error class, so
            # checking the error class against it would pass
            # vacuously. Check the verdict through the records.
            assert row["audited optimum"] is not None
            assert row["audit trail"], row["instance"]
    by_uid = {r.uid: r for r in load_records()}
    for family, want in expected.items():
        for uid, stratum in want:
            rec = by_uid[uid]
            assert rec.audit_stratum == stratum
            if stratum == "core":
                assert rec.verdict == "material_error", uid
            else:
                assert rec.verdict != "material_error", uid


def test_industryor_empty_dev_table_explained_from_data():
    _summary, rows = family_demo("industryor")
    assert rows == []
    assert sorted(composite_outside_dev("industryor")) == [
        ("industryor-23", "disputed_reading")
    ]
    # The empty-table explanation is built from that data for any
    # family; the page text must not hard-code one family.
    app = (DEMO_DIR / "streamlit_app.py").read_text(encoding="utf-8")
    assert "composite_outside_dev(FAMILIES[family_label])" in app
    assert "For IndustryOR the single disputed instance" not in app


def test_no_superseded_current_claims_in_demo():
    # Case-insensitive substring scan over the demo files and the
    # package modules a reader sees first (verify, cli, package
    # docstring). Historical labelled mentions in the long
    # READMEs and changelog are out of scope here; they carry
    # dated superseded labels and are checked by seat review.
    stale_claims = (
        "6 of 34", "6/34", "18 of 109", "18/109",
        "34 of 109", "34/109", "43 of 127", "43/127",
        "42 of 127", "42/127", "materially wrong",
        "corrected answers", "material errors",
        "paraphrase only", "correspondence private",
        "also live", "live demo", "run live",
        "industryor material", "nl4opt material",
    )
    paths = [DEMO_DIR / name for name in
             ("streamlit_app.py", "README.md", "demo_core.py",
              "requirements.txt")]
    pkg = DEMO_DIR.parent / "live" / "src" / "benchtruthai"
    # Fail, never silently skip: without the package tree this
    # scan would not cover verify/cli/__init__ at all.
    assert pkg.is_dir(), f"package tree missing, stale scan incomplete: {pkg}"
    paths += [pkg / name for name in
              ("verify.py", "cli.py", "__init__.py")]
    for path in paths:
        text = path.read_text(encoding="utf-8").lower()
        for stale in stale_claims:
            assert stale not in text, (path.name, stale)


def test_silent_defined_and_streamlit_pinned_for_width():
    for name in ("streamlit_app.py", "README.md", "demo_core.py"):
        text = (DEMO_DIR / name).read_text(encoding="utf-8")
        assert "does not say whether the variables" in text, name
        assert "must be whole numbers" in text, name
    req = (DEMO_DIR / "requirements.txt").read_text(encoding="utf-8")
    # st.dataframe(width="stretch") needs Streamlit 1.49 or later.
    assert "streamlit>=1.49" in req
    assert "benchtruthai==0.1.5" in req


def test_family_counts_line_matches_data_and_page_uses_it():
    records = load_records()
    parts = []
    for family, label in (("nl4opt", "NL4Opt"), ("mamo", "MAMO"),
                          ("industryor", "IndustryOR")):
        rows = [r for r in records if r.family == family]
        composite = sum(1 for r in rows if r.audit_stratum in COMPOSITE_STRATA)
        confirmed = sum(1 for r in rows if r.verdict == "material_error")
        parts.append(f"{label} {composite} of {len(rows)} composite, "
                     f"{confirmed} confirmed errors")
    assert family_counts_line() == "Family composite counts: " + "; ".join(parts) + "."
    app = (DEMO_DIR / "streamlit_app.py").read_text(encoding="utf-8")
    assert "family_counts_line()" in app
    assert "NL4Opt 11 of 40" not in app


def test_footer_privacy_maintainer_honest():
    app = (DEMO_DIR / "streamlit_app.py").read_text(encoding="utf-8")
    assert "huggingface.co/spaces" not in app
    assert "benchtruthai 0.1.5, dataset v1.0.5. Composite 13 of 109" in app and "IndustryOR has 0 confirmed errors" in app
    assert "live on PyPI; demo deployment not yet" in app
    assert "MAINTAINER-RESPONSE-RECORD.md" in app
    assert "Streamlit and the hosting platform may collect" in app
    assert "does not claim they collect nothing" in app


def test_streamlit_app_compiles():
    source = (DEMO_DIR / "streamlit_app.py").read_text()
    compile(source, "streamlit_app.py", "exec")
