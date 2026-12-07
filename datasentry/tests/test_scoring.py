from datasentry.audit import audit_csv
from datasentry.scoring import calculate_health_score


def test_health_score_range():
    result = audit_csv("sample_data/example.csv")
    health = calculate_health_score(result)
    assert 0 <= health["score"] <= 100


def test_perfect_dataset(tmp_path):
    path = tmp_path / "clean.csv"
    path.write_text("a,b\n1,10\n2,20\n3,30\n")
    result = audit_csv(path)
    health = calculate_health_score(result)
    assert health["score"] == 100


def test_empty_dataset(tmp_path):
    path = tmp_path / "empty.csv"
    path.write_text("a,b\n")
    result = audit_csv(path)
    health = calculate_health_score(result)
    assert health["score"] == 0


def test_constant_columns(tmp_path):
    path = tmp_path / "constant.csv"
    path.write_text("a,b\n1,10\n1,20\n1,30\n")
    result = audit_csv(path)
    health = calculate_health_score(result)
    assert health["components"]["variability"] == 50
