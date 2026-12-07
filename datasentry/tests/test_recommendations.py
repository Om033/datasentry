from datasentry.audit import audit_csv
from datasentry.recommendations import generate_recommendations


def test_duplicate_recommendation(tmp_path):
    path = tmp_path / "data.csv"
    path.write_text("a,b\n1,2\n1,2\n")
    result = audit_csv(path)
    recommendations = generate_recommendations(result)
    assert any("duplicate" in r.lower() for r in recommendations)


def test_clean_dataset(tmp_path):
    path = tmp_path / "clean.csv"
    path.write_text("a,b\n1,10\n2,20\n3,30\n")
    result = audit_csv(path)
    recommendations = generate_recommendations(result)
    assert "No major data quality issues" in recommendations[0]


def test_empty_dataset(tmp_path):
    path = tmp_path / "empty.csv"
    path.write_text("a,b\n")
    result = audit_csv(path)
    assert generate_recommendations(result) == [
        "The dataset contains no records."
    ]
