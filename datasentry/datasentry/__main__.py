
import argparse
from pathlib import Path
from .audit import audit_csv, render_markdown
from .dashboard import render_html


def main():
    parser = argparse.ArgumentParser(
        prog="datasentry",
        description="Audit a CSV dataset before machine-learning work."
    )

    parser.add_argument("csv_file")
    parser.add_argument("--target")
    parser.add_argument(
        "--format",
        choices=["markdown", "html"],
        default="markdown"
    )
    parser.add_argument("--output")

    args = parser.parse_args()

    output = args.output or (
        "datasentry-report.html"
        if args.format == "html"
        else "datasentry-report.md"
    )

    try:
        result = audit_csv(args.csv_file, target=args.target)

        if args.format == "html":
            report = render_html(result)
        else:
            report = render_markdown(result)

        Path(output).write_text(report, encoding="utf-8")

    except (OSError, ValueError) as exc:
        parser.error(str(exc))

    print(f"Audit complete: {output}")


if __name__ == "__main__":
    main()
