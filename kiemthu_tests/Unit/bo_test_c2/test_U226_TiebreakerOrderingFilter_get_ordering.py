# U226 (TiebreakerOrderingFilter.get_ordering) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from rest_framework import filters
from pretalx.api.filters.ordering import TiebreakerOrderingFilter


pytestmark = pytest.mark.unit

def _make_queryset(pk_name="id", pk_attname="id"):
    pk = SimpleNamespace(name=pk_name, attname=pk_attname)
    model = SimpleNamespace(_meta=SimpleNamespace(pk=pk))
    return SimpleNamespace(model=model)


@pytest.mark.parametrize(
    ("super_ordering", "pk_name", "pk_attname", "expected"),
    (
        (None, "id", "id", ["pk"]),
        (["title", "-created"], "id", "id", ["title", "-created", "pk"]),
        (["-pk"], "id", "id", ["-pk"]),
        (["title", "id"], "id", "id", ["title", "id"]),
        (["-custom_id"], "custom", "custom_id", ["-custom_id"]),
    ),
)
def test_tiebreaker_ordering_filter_get_ordering(
    monkeypatch, super_ordering, pk_name, pk_attname, expected
):
    monkeypatch.setattr(
        filters.OrderingFilter,
        "get_ordering",
        lambda self, request, queryset, view: super_ordering,
    )
    ordering_filter = TiebreakerOrderingFilter()
    queryset = _make_queryset(pk_name=pk_name, pk_attname=pk_attname)

    result = ordering_filter.get_ordering(SimpleNamespace(), queryset, SimpleNamespace())

    assert result == expected
