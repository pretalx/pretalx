# U159 (daterange_es) — Bộ test Phân hoạch
import datetime as dt
import pytest
from django.utils.translation import override
from pretalx.common.text.daterange import daterange_es


@pytest.mark.parametrize('date_from, date_to, expected', [(dt.date(2025, 5, 10), dt.date(2025, 5, 12), '10 - 12 de mayo de 2025'), (dt.date(2025, 5, 7), dt.date(2025, 5, 5), '7 - 5 de mayo de 2025'), (dt.date(2025, 3, 10), dt.date(2025, 5, 12), '10 de marzo - 12 de mayo de 2025'), (dt.date(2024, 6, 1), dt.date(2025, 6, 1), '')], ids=['U159-BB-01', 'U159-BB-02', 'U159-BB-03', 'U159-BB-04'])
def test_daterange_es(date_from, date_to, expected):
    with override("es"):
        assert daterange_es(date_from, date_to) == expected
