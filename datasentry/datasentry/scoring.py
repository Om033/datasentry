
def calculate_health_score(result):
    rows = result["rows"]
    columns = result["columns"]
    column_count = result["column_count"]

    total_cells = rows * column_count
    missing = sum(c["missing"] for c in columns)

    duplicates = result["duplicate_rows"]

    constant_columns = sum(
        1 for c in columns if c["unique"] == 1
    )

    numeric_columns = [
        c for c in columns if "numeric" in c
    ]

    outliers = sum(
        c["numeric"]["possible_outliers"]
        for c in numeric_columns
    )

    numeric_cells = sum(
        rows - c["missing"] for c in numeric_columns
    )

    if rows == 0 or column_count == 0:
        return {
            "score": 0,
            "grade": "Empty Dataset",
            "components": {}
        }

    completeness = 100 * (1 - missing / total_cells)
    uniqueness = 100 * (1 - duplicates / rows)
    variability = 100 * (1 - constant_columns / column_count)

    outlier_quality = (
        100 * (1 - outliers / numeric_cells)
        if numeric_cells else 100
    )

    score = round(
        completeness * 0.35
        + uniqueness * 0.25
        + outlier_quality * 0.20
        + variability * 0.20,
        1
    )

    if score >= 90:
        grade = "Excellent"
    elif score >= 75:
        grade = "Good"
    elif score >= 50:
        grade = "Needs Improvement"
    else:
        grade = "Poor"

    return {
        "score": score,
        "grade": grade,
        "components": {
            "completeness": round(completeness, 1),
            "uniqueness": round(uniqueness, 1),
            "outlier_quality": round(outlier_quality, 1),
            "variability": round(variability, 1)
        }
    }
