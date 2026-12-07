from pathlib import Path
import pandas as pd

def audit_csv(csv_path, target=None):
    path = Path(csv_path)
    if not path.is_file():
        raise ValueError(f"File not found: {path}")

    try:
        df = pd.read_csv(path)
    except Exception as exc:
        raise ValueError(f"Could not read CSV: {exc}") from exc

    if df.empty and len(df.columns) == 0:
        raise ValueError("The CSV contains no columns.")
    if target and target not in df.columns:
        raise ValueError(f"Target column '{target}' was not found.")

    columns = []
    for name in df.columns:
        series = df[name]
        item = {
            "name": str(name),
            "dtype": str(series.dtype),
            "missing": int(series.isna().sum()),
            "missing_pct": float(series.isna().mean() * 100),
            "unique": int(series.nunique(dropna=True)),
        }

        if pd.api.types.is_numeric_dtype(series):
            clean = series.dropna()
            if not clean.empty:
                q1, q3 = clean.quantile([0.25, 0.75])
                iqr = q3 - q1
                lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
                item["numeric"] = {
                    "min": float(clean.min()),
                    "median": float(clean.median()),
                    "max": float(clean.max()),
                    "possible_outliers": int(
                        ((clean < lower) | (clean > upper)).sum()
                    ),
                }
        columns.append(item)

    class_balance = None
    if target:
        counts = df[target].value_counts(dropna=False)
        class_balance = [
            {"label": str(label), "count": int(count)}
            for label, count in counts.items()
        ]

    return {
        "file": path.name,
        "rows": int(len(df)),
        "column_count": int(len(df.columns)),
        "duplicate_rows": int(df.duplicated().sum()),
        "columns": columns,
        "target": target,
        "class_balance": class_balance,
    }

def render_markdown(result):
    lines = [
        f"# DataSentry report: {result['file']}",
        "",
        "## Dataset overview",
        "",
        f"- Rows: **{result['rows']}**",
        f"- Columns: **{result['column_count']}**",
        f"- Duplicate rows: **{result['duplicate_rows']}**",
        "",
        "## Column health",
        "",
        "| Column | Type | Missing | Missing % | Unique | Possible outliers |",
        "|---|---|---:|---:|---:|---:|",
    ]

    for col in result["columns"]:
        outliers = col.get("numeric", {}).get("possible_outliers", "-")
        lines.append(
            f"| {col['name']} | {col['dtype']} | {col['missing']} | "
            f"{col['missing_pct']:.1f}% | {col['unique']} | {outliers} |"
        )

    if result["target"] is not None:
        lines += [
            "",
            f"## Class balance: `{result['target']}`",
            "",
            "| Class | Rows |",
            "|---|---:|",
        ]
        for item in result["class_balance"]:
            lines.append(f"| {item['label']} | {item['count']} |")

    lines += [
        "",
        "> Outlier counts are IQR-based flags for investigation, not proof of bad data.",
        "DataSentry does not modify the input file.",
        "",
    ]
    return "\n".join(lines)

