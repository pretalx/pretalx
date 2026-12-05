# U159 (daterange_es) — Bộ test Biên
import datetime as dt
import pytest
from django.utils.translation import override
from pretalx.common.text.daterange import daterange_es


@pytest.mark.parametrize('date_from, date_to, expected', [(dt.date(2025, 5, 5), dt.date(2025, 5, 5), '5 de mayo de 2025')], ids=['U159-BB-05'])
def test_daterange_es(date_from, date_to, expected):
    with override("es"):
        assert daterange_es(date_from, date_to) == expected
