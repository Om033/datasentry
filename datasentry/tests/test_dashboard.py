
from datasentry.audit import audit_csv
from datasentry.dashboard import render_html


def test_dashboard_generation():
    result = audit_csv("sample_data/example.csv")
    html = render_html(result)

    assert "<!DOCTYPE html>" in html
    assert "DataSentry" in html
    assert "Column Health" in html
    assert "Missing Values" in html


def test_class_distribution():
    result = audit_csv(
        "sample_data/example.csv", target="outcome"
    )
    html = render_html(result)

    assert "Class Distribution" in html
    assert "outcome" in html


def test_dashboard_without_target():
    result = audit_csv("sample_data/example.csv")
    html = render_html(result)

    assert "Class Distribution" not in html


def test_html_security():
    result = audit_csv("sample_data/example.csv")
    result["file"] = "<script>alert(1)</script>"
    html = render_html(result)

    assert "<script>" not in html
    assert "&lt;script&gt;" in html
