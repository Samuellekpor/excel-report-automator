import pandas as pd

from insights import _looks_datetime, coerce_datetime


def test_mixed_date_formats_are_recognised_and_parsed():
    s = pd.Series(["2024-01-05", "2024/02/10", "March 3 2024", "2024-04-01", "2024-05-12"])
    assert _looks_datetime(s)
    assert coerce_datetime(s).notna().all()


def test_day_first_column_is_read_one_way():
    # 13/01 can only be day-first, so 05/01 is 5 January, not 1 May.
    s = pd.Series(["05/01/2024", "13/01/2024", "20/01/2024", "02/02/2024"])
    assert [d.date().isoformat() for d in coerce_datetime(s)] == [
        "2024-01-05", "2024-01-13", "2024-01-20", "2024-02-02",
    ]


def test_month_first_column_stays_month_first():
    s = pd.Series(["01/05/2024", "01/13/2024"])
    assert [d.date().isoformat() for d in coerce_datetime(s)] == ["2024-01-05", "2024-01-13"]
