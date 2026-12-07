[![DataSentry CI](https://github.com/Om033/datasentry/actions/workflows/ci.yml/badge.svg)](https://github.com/Om033/datasentry/actions/workflows/ci.yml)


# DataSentry

An open-source Python toolkit for detecting dataset quality issues before machine learning.

DataSentry helps developers, data scientists, and students identify potential data problems before training their models.

## Features

- Missing value detection
- Duplicate row detection
- Column data type analysis
- Unique value analysis
- IQR-based outlier detection
- Target class distribution analysis
- Markdown reports
- Interactive-free, standalone HTML dashboards
- Automated testing
- Dataset health scoring (0-100)
- Automatic data quality recommendations

## Installation

Clone the repository:

```bash
git clone https://github.com/Om033/datasentry.git
cd datasentry
pip install -r requirements.txt
```

## Usage

Generate a Markdown report:

```bash
python -m datasentry sample_data/example.csv
```

Generate an HTML dashboard:

```bash
python -m datasentry sample_data/example.csv --target outcome --format html
```

## Technology Stack

- Python
- Pandas
- HTML
- CSS
- Pytest

## Running Tests

```bash
pip install -r requirements-dev.txt
python -m pytest -v
```

## Roadmap

- Correlation analysis
- Data leakage warnings
- Support for additional file formats
- PyPI distribution

## Contributing

Contributions, bug reports, and feature suggestions are welcome.

## License

Released under the MIT License.

## Dashboard Preview

![DataSentry Dashboard](docs/dashboard.png)


