from datasentry.audit import audit_csv, render_markdown

def test_audit_reports_duplicates_missing_and_target(tmp_path):
    csv = tmp_path / "tiny.csv"
    csv.write_text("age,label\n20,yes\n, no\n20,yes\n", encoding="utf-8")
    result = audit_csv(csv, target="label")
    assert result["rows"] == 3
    assert result["duplicate_rows"] == 1
    age = next(c for c in result["columns"] if c["name"] == "age")
    assert age["missing"] == 1
    assert result["class_balance"] is not None

def test_markdown_report_contains_overview(tmp_path):
    csv = tmp_path / "tiny.csv"
    csv.write_text("x\n1\n2\n", encoding="utf-8")
    report = render_markdown(audit_csv(csv))
    assert "Dataset overview" in report
    assert "Column health" in report
