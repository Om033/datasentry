# DataSentry

**A lightweight dataset health checker for machine-learning projects.**

DataSentry inspects CSV files before model training and produces a readable report about missing values, duplicate rows, data types, unique values, numeric ranges, possible outliers, and class balance for a selected target column.

> Status: early-stage MVP. Contributions and issue reports are welcome.

## Why DataSentry?
Data quality problems can quietly affect model training. DataSentry gives students and developers a quick first-pass audit without requiring a notebook.

## Features
- CSV loading with clear error messages
- Row/column counts and duplicate-row detection
- Missing-value counts and percentages
- Data-type and unique-value summaries
- Numeric min, median, max, and IQR-based possible-outlier counts
- Optional target-column class balance
- Markdown report output

## Quick start
Requires Python 3.10 or newer.

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python -m datasentry sample_data/example.csv --target outcome --output report.md
```

Open `report.md` to view the audit.

## Example
```bash
python -m datasentry path/to/data.csv --target label --output audit.md
```

## Development
```bash
pip install -r requirements-dev.txt
pytest
```

## Limitations
This is a first-pass diagnostic tool, not a substitute for domain knowledge. IQR outlier flags are only prompts for investigation; they do not prove that a value is erroneous. DataSentry does not modify the source dataset.

## Roadmap
- [ ] HTML report output
- [ ] JSON output for automation
- [ ] More robust handling of very large files
- [ ] Optional correlation and leakage-warning checks

## Contributing
Issues, bug reports, documentation improvements, and pull requests are welcome. Please include a small reproducible example when reporting a bug.

## License
MIT. See [LICENSE](LICENSE).
