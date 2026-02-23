# Most Active Cookie

A command line program in python to process the cookie log file and return the most active cookie for a specific day.

## Demo

**Example command**
```bash
python src/most_active_cookie.py -f cookie_log.csv -d 2018-12-09
```

## How It’s Made

**Tech used:** Python with standard libraries (`argparse`, `csv`, `datetime`, `collections.Counter`, `pathlib`), `pytest`

### Approach
- **CLI parsing**
  - `-f` parameter for the input CSV path
  - `-d` parameter for the target date 
  - The `-d` argument is validated, normalised and converted into a `date` object using `parse_date`.

- **Core logic**
  - The function`find_most_active_cookies` reads the CSV.
  - A counter tracks how many times each cookie appears on the target date.
  - All cookies that are equal to the maximum count are returned.

- **Output**
  - The CLI prints each winning cookie on its own line.

## Optimizations
- Given that the log is sorted with most recent entries first, so once the scan reaches a date earlier than the target date, the program stops.

## Setup & Testing


```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install pytest
python -m pytest
```

