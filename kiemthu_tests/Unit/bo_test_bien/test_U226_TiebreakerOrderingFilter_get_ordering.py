# U226 (TiebreakerOrderingFilter.get_ordering) — Bộ test Biên & Cận biên


from types import SimpleNamespace


import pytest


from django.test import RequestFactory


from rest_framework.request import Request


from pretalx.api.filters.ordering import TiebreakerOrderingFilter


from pretalx.submission.models import Submission


def _make_request(query=""):
    # Tham số ordering thật của pretalx là "o" (ORDERING_PARAM), xem SAI_BANG.md
    rf = RequestFactory()
    return Request(rf.get(f"/{query.replace('?ordering=', '?o=')}"))


@pytest.mark.parametrize('query, ordering_fields, pk_name, pk_attname, expected', [('', ['title'], 'id', 'id', ['pk']), ('?ordering=title', ['title'], 'id', 'id', ['title', 'pk'])], ids=['U226-BB-05', 'U226-BB-06'])
def test_tiebreaker_ordering_filter(query, ordering_fields, pk_name, pk_attname, expected):
    flt = TiebreakerOrderingFilter()
    view = SimpleNamespace(ordering=None, ordering_fields=ordering_fields)
    if pk_name == "id":
        qs = SimpleNamespace(model=Submission)
    else:
        qs = SimpleNamespace(
            model=SimpleNamespace(
                _meta=SimpleNamespace(pk=SimpleNamespace(name=pk_name, attname=pk_attname))
            )
        )
    assert flt.get_ordering(_make_request(query), qs, view) == expected
