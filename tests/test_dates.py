import pandas as pd

from insights import _looks_datetime, coerce_datetime


def test_mixed_date_formats_are_recognised_and_parsed():
    s = pd.Series(["2024-01-05", "2024/02/10", "March 3 2024", "2024-04-01", "2024-05-12"])
    assert _looks_datetime(s)
    assert coerce_datetime(s).notna().all()
