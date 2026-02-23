import pytest
from datetime import date
from pathlib import Path

from src.most_active_cookie import find_most_active_cookies

# Function to write the testing data into a file
def write_csv(path: Path, content: str) -> None:
    path.write_text(content)


@pytest.mark.parametrize(
    "csv_text,target_date,expected",
    [
        (
            # single winner
            """cookie,timestamp
            A,2018-12-09T14:19:00+00:00
            B,2018-12-09T10:13:00+00:00
            A,2018-12-09T06:19:00+00:00
            B,2018-12-08T22:03:00+00:00
            """,
            date(2018, 12, 9),
            ["A"],
        ),
        (
            # tie with multiple winners
            """cookie,timestamp
            B,2018-12-09T14:19:00+00:00
            A,2018-12-09T10:13:00+00:00
            A,2018-12-09T06:19:00+00:00
            B,2018-12-09T05:00:00+00:00
            """,
            date(2018, 12, 9),
            ["A", "B"],
        ),
        (
            # no rows for date
            """cookie,timestamp
            A,2018-12-08T14:19:00+00:00
            B,2018-12-08T10:13:00+00:00
            """,
            date(2018, 12, 9),
            [],
        ),
        (
            # different timezone
            """cookie,timestamp
            B,2018-12-09T23:30:00-02:00
            B,2018-12-09T23:50:00-02:00
            B,2018-12-09T08:00:00+00:00
            A,2018-12-10T00:30:00+01:00
            A,2018-12-09T10:00:00+00:00
            """,
            date(2018, 12, 9),
            ["A"],
),
    ],
)
def test_find_most_active_cookies_cases(tmp_path: Path, csv_text: str, target_date: date, expected: list[str]) -> None:
    f = tmp_path / "test.csv"
    write_csv(f, csv_text)

    assert find_most_active_cookies(f, target_date) == expected


@pytest.mark.parametrize(
    "csv_text,target_date,expected",
    [
        (
            # has missing cookie and timestamp values, but should still find winners
            """cookie,timestamp
            A,2018-12-09T14:19:00+00:00
            ,2018-12-09T10:13:00+00:00
            B,
            C,2018-12-09T06:19:00+00:00
            """,
            date(2018, 12, 9),
            ["A", "C"],
        ),
    ],
)
def test_find_most_active_cookies_bad_rows(tmp_path: Path, csv_text: str, target_date: date, expected: list[str]) -> None:
    f = tmp_path / "test.csv"
    write_csv(f, csv_text)

    assert find_most_active_cookies(f, target_date) == expected
