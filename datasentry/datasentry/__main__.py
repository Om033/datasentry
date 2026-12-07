import argparse
from pathlib import Path
from .audit import audit_csv, render_markdown

def main():
    parser = argparse.ArgumentParser(
        prog="datasentry",
        description="Audit a CSV dataset before machine-learning work."
    )
    parser.add_argument("csv_file")
    parser.add_argument("--target")
    parser.add_argument("--output", default="datasentry-report.md")
    args = parser.parse_args()

    try:
        result = audit_csv(args.csv_file, target=args.target)
        Path(args.output).write_text(
            render_markdown(result), encoding="utf-8"
        )
    except (OSError, ValueError) as exc:
        parser.error(str(exc))

    print(f"Audit complete: {args.output}")

if __name__ == "__main__":
    main()
