import datetime as dt

import pytest
from django.utils.translation import override

from pretalx.common.text.daterange import daterange_es


@pytest.mark.parametrize(
    "date_from, date_to, expected",
    [
        (dt.date(2025, 5, 10), dt.date(2025, 5, 12), "10 - 12 de mayo de 2025"),
        (dt.date(2025, 5, 7), dt.date(2025, 5, 5), "7 - 5 de mayo de 2025"),
        (dt.date(2025, 3, 10), dt.date(2025, 5, 12), "10 de marzo - 12 de mayo de 2025"),
        (dt.date(2024, 6, 1), dt.date(2025, 6, 1), ""),
        (dt.date(2025, 5, 5), dt.date(2025, 5, 5), "5 de mayo de 2025"),
        (dt.date(2025, 5, 5), dt.date(2025, 5, 6), "5 - 6 de mayo de 2025"),
        (dt.date(2025, 4, 30), dt.date(2025, 5, 1), "30 de abril - 1 de mayo de 2025"),
        (dt.date(2024, 12, 31), dt.date(2025, 1, 1), ""),
    ],
    ids=[f"U159-BB-0{i}" for i in range(1, 9)],
)
def test_daterange_es(date_from, date_to, expected):
    with override("es"):
        assert daterange_es(date_from, date_to) == expected
