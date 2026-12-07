def generate_recommendations(result):
    recommendations = []

    if result["rows"] == 0:
        return ["The dataset contains no records."]

    if result["duplicate_rows"] > 0:
        recommendations.append(
            "Investigate duplicate rows before model training."
        )

    for col in result["columns"]:
        name = col["name"]

        if col["missing"] > 0:
            recommendations.append(
                f"{name}: Consider missing value imputation or removal."
            )

        if col["unique"] == 1:
            recommendations.append(
                f"{name}: Constant column. Consider removing it."
            )

        if col.get("numeric", {}).get("possible_outliers", 0) > 0:
            recommendations.append(
                f"{name}: Investigate potential outliers."
            )

    balance = result.get("class_balance")

    if balance and len(balance) > 1:
        counts = [item["count"] for item in balance]

        if max(counts) / min(counts) >= 3:
            recommendations.append(
                "Potential class imbalance. Consider class weights or resampling."
            )

    if not recommendations:
        recommendations.append(
            "No major data quality issues detected by current checks."
        )

    return recommendations
