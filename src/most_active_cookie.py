import argparse
import csv
import sys
from collections import Counter
from datetime import date, datetime, timezone
from pathlib import Path



def parse_date(date_str: str) -> date:
    try:
        return datetime.strptime(date_str, "%Y-%m-%d").date()
    except ValueError:
        raise argparse.ArgumentTypeError(f"Invalid date format: '{date_str}'. Expected YYYY-MM-DD.")


def find_most_active_cookies(file_path: Path, target_date: date) -> list[str]:
    """
    Read a CSV file containing cookie data and find the most active cookies for a given date.
    """ 

    counts = Counter()

    with file_path.open(newline = '') as f:
        reader = csv.DictReader(f)
        for row in reader:
            cookie = (row.get('cookie') or '').strip()
            timestamp_str = (row.get('timestamp') or '').strip()

            # Skip rows with missing cookie or timestamp
            if not cookie or not timestamp_str:
                continue

            # To handle different timezones.
            ts_utc = datetime.fromisoformat(timestamp_str).astimezone(timezone.utc)
            row_date = ts_utc.date()
            if row_date == target_date:
                counts[cookie] += 1

            elif row_date < target_date:
                break


    if not counts:
        return []
    else:
        max_count = max(counts.values())
        most_active = [cookie for cookie, count in counts.items() if count == max_count]
        return sorted(most_active)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Find the most active cookie for a given date."
    )
    parser.add_argument(
        "-f",
        "--file",
        required=True,
        type=Path,
        help="The path to the CSV file containing cookie data.",
    )
    parser.add_argument(
        "-d",
        "--date",
        required=True,
        type=parse_date,
        help="The date (in YYYY-MM-DD format) for which to find the most active cookie.",
    )
    return parser


def main(argv: list[str]) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        winners = find_most_active_cookies(args.file, args.date)
        for cookie in winners:
            # So that the outputs are returned in separate lines
            print(cookie)
        return 0
    except FileNotFoundError:
        print(f"Error: File not found: {args.file}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))