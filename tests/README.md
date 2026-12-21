[GridPulse](../README.md) / Tests

# Reading an indicator export

[![Feed utilities](https://github.com/a-defaultt/GridPulse/actions/workflows/unit-tests.yml/badge.svg?branch=master)](https://github.com/a-defaultt/GridPulse/actions/workflows/unit-tests.yml)

An analyst reviewing an indicator needs to know where it came from and how much weight to give it. Here are four columns from an example produced by the CSV exporter using three fictional records.

![Two example domains and a documentation IP address with different sources and confidence levels.](../assets/indicator-export.png)

| Field | What a reader can tell |
| --- | --- |
| Type | Whether the value is a domain or an address |
| Value | Which indicator was recorded |
| Source | Whether an article or a feed supplied the indicator |
| Confidence | How the input labelled the indicator, independent of whether it was seen locally |

The first row illustrates the fallback for a record that has an article title and no source label. It is marked `article_extraction`. The other two retain the source provided with the input.

## Run the offline checks

From the project root, use a Python environment with pytest, pytz and python-dateutil installed.

```sh
python -m pytest -q tests/test_csv_utils.py tests/test_datetime_utils.py
```

The [CSV test](test_csv_utils.py) checks that the exporter preserves optional fields and leaves them empty when absent. The [timestamp tests](test_datetime_utils.py) check UTC handling, serialization and RSS parsing.

The badge covers these four tests. External delivery and live data collection are outside their scope.
