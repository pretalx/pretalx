# U159 (daterange_es) — Bộ test Biên & Cận biên


import datetime as dt


import pytest


from django.utils.translation import override


from pretalx.common.text.daterange import daterange_es


@pytest.mark.parametrize('date_from, date_to, expected', [(dt.date(2025, 5, 5), dt.date(2025, 5, 5), '5 de mayo de 2025'), (dt.date(2025, 5, 5), dt.date(2025, 5, 6), '5 - 6 de mayo de 2025'), (dt.date(2025, 4, 30), dt.date(2025, 5, 1), '30 de abril - 1 de mayo de 2025'), (dt.date(2024, 12, 31), dt.date(2025, 1, 1), '')], ids=['U159-BB-05', 'U159-BB-06', 'U159-BB-07', 'U159-BB-08'])
def test_daterange_es(date_from, date_to, expected):
    with override("es"):
        assert daterange_es(date_from, date_to) == expected
