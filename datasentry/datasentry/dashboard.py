
from html import escape
from .scoring import calculate_health_score
from .recommendations import generate_recommendations


def render_html(result):
    health = calculate_health_score(result)
    recommendations = generate_recommendations(result)
    recommendation_html = "".join(
        f"<li class='recommendation'><span class='warning-icon'>&#9888;</span><span>{escape(item)}</span></li>" for item in recommendations
    )
    columns = result["columns"]
    missing = sum(c["missing"] for c in columns)
    outliers = sum(
        c.get("numeric", {}).get("possible_outliers", 0)
        for c in columns
    )

    table_rows = ""

    for col in columns:
        pct = col["missing_pct"]
        flagged = col.get("numeric", {}).get(
            "possible_outliers", "-"
        )

        table_rows += f"""
        <tr>
            <td>{escape(col['name'])}</td>
            <td>{escape(col['dtype'])}</td>
            <td>{col['missing']}</td>
            <td>
                <div class="track">
                    <div class="bar" style="width:{pct:.1f}%"></div>
                </div>
                {pct:.1f}%
            </td>
            <td>{col['unique']}</td>
            <td>{flagged}</td>
        </tr>
        """

    class_chart = ""

    if result["class_balance"]:
        class_chart = f"""
        <h2>Class Distribution: {escape(result['target'])}</h2>
        """

        for item in result["class_balance"]:
            pct = item["count"] / max(result["rows"], 1) * 100

            class_chart += f"""
            <p>{escape(item['label'])}: {item['count']} ({pct:.1f}%)</p>
            <div class="track">
                <div class="class-bar" style="width:{pct:.1f}%"></div>
            </div>
            """

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>DataSentry Dashboard</title>
<style>
    * {{ box-sizing: border-box; }}
    body {{
        background: #0f172a;
        color: #e2e8f0;
        font-family: Arial, sans-serif;
        padding: 30px;
        max-width: 1400px;
        margin: auto;
    }}
    h1 {{ color: #38bdf8; }}
    h2 {{ margin-top: 35px; }}
    .subtitle {{ color: #94a3b8; }}
    .cards {{
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
        gap: 16px;
        margin: 30px 0;
    }}
    .card {{
        background: #1e293b;
        border: 1px solid #334155;
        padding: 22px;
        border-radius: 12px;
    }}
    .card strong {{
        display: block;
        font-size: 30px;
        margin-top: 12px;
    }}
    table {{
        width: 100%;
        border-collapse: collapse;
        background: #1e293b;
    }}
    th, td {{
        padding: 15px;
        text-align: left;
        border-bottom: 1px solid #334155;
    }}
    th {{ color: #38bdf8; }}
    .track {{
        background: #334155;
        height: 10px;
        border-radius: 6px;
        overflow: hidden;
    }}
    .bar {{
        background: #f97316;
        height: 100%;
    }}
    .class-bar {{
        background: #38bdf8;
        height: 100%;
    }}
    .table-wrapper {{ overflow-x: auto; }}
    footer {{
        margin-top: 40px;
        color: #94a3b8;
        font-size: 13px;
    }}

    .recommendations {{
        list-style: none;
        padding: 0;
        margin: 0;
    }}
    .recommendation {{
        display: flex;
        align-items: center;
        gap: 15px;
        padding: 16px;
        margin-bottom: 12px;
        background: #0f172a;
        border-left: 3px solid #fbbf24;
        border-radius: 8px;
        line-height: 1.6;
    }}
    .recommendation:last-child {{
        margin-bottom: 0;
    }}
    .warning-icon {{
        color: #fbbf24;
        font-size: 22px;
        flex-shrink: 0;
    }}
</style>
</head>
<body>
    <h1>DataSentry</h1>
    <p class="subtitle">Dataset Health Dashboard</p>
    <p>File: {escape(result['file'])}</p>

    <div class="cards">
        <div class="card">Health Score<strong>{health["score"]}/100</strong>{health["grade"]}</div>
        <div class="card">Rows<strong>{result['rows']}</strong></div>
        <div class="card">Columns<strong>{result['column_count']}</strong></div>
        <div class="card">Missing Values<strong>{missing}</strong></div>
        <div class="card">Duplicates<strong>{result['duplicate_rows']}</strong></div>
        <div class="card">Outlier Flags<strong>{outliers}</strong></div>
    </div>

    <h2>Column Health</h2>
    <div class="table-wrapper">
        <table>
            <thead>
                <tr>
                    <th>Column</th>
                    <th>Type</th>
                    <th>Missing</th>
                    <th>Missing %</th>
                    <th>Unique</th>
                    <th>Outliers</th>
                </tr>
            </thead>
            <tbody>{table_rows}</tbody>
        </table>
    </div>

    {class_chart}

    <h2>Recommended Actions</h2>
    <div class="card">
        <ul class="recommendations">{recommendation_html}</ul>
    </div>

    <footer>
        Generated by DataSentry.
        IQR-based outlier flags require investigation.
        The original dataset remains unchanged.
    </footer>
</body>
</html>"""



