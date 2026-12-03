# data-cleaner

A small Python package for basic dataset cleaning.

## Installation

```bash
pip install example-package-satyam-dubey99
```

## Usage

```python
import pandas as pd
from data_cleaner import transform_data

df = pd.read_csv("data.csv")
cleaned_df, report = transform_data(df)

print(cleaned_df)
print(report)
```

## Features

- Detect and remove exact duplicate rows
- Fill missing numerical values with the column median
- Fill missing non-numerical values with `"Unknown"`
- Return a cleaning action report

## Development

Install the build tools:

```bash
python -m pip install --upgrade build
```

Build the package:

```bash
python -m build
```

The distribution files will be created in the `dist/` directory.

## License

Add your chosen `LICENSE` file here before publishing.
