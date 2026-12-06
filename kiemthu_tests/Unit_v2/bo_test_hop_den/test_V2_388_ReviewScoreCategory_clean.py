"""V2-388 (ReviewScoreCategory.clean) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): is_independent, _state.adding, category non-independent khác trong event
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest
from django.core.exceptions import ValidationError

from pretalx.submission.models import ReviewScoreCategory


class _StubScoreCategoryQuerySet:
    def __init__(self, categories):
        self._categories = list(categories)

    def exclude(self, *, pk):
        return _StubScoreCategoryQuerySet(
            [c for c in self._categories if c.pk != pk]
        )

    def filter(self, *, is_independent):
        return _StubScoreCategoryQuerySet(
            [c for c in self._categories if c.is_independent == is_independent]
        )

    def exists(self):
        return bool(self._categories)


def _make_categories(monkeypatch, specs):
    event = SimpleNamespace()
    categories = []
    for pk, is_independent, adding in specs:
        cat = object.__new__(ReviewScoreCategory)
        cat._state = SimpleNamespace(adding=adding)
        cat.pk = pk
        cat.is_independent = is_independent
        cat._fake_event = event
        categories.append(cat)
    event.score_categories = _StubScoreCategoryQuerySet(categories)
    monkeypatch.setattr(
        ReviewScoreCategory, "event", property(lambda self: self._fake_event)
    )
    return categories


def test_V2_388_BB_01(monkeypatch):
    (cat,) = _make_categories(monkeypatch, [(1, False, False)])
    cat.clean()


def test_V2_388_BB_02(monkeypatch):
    (cat,) = _make_categories(monkeypatch, [(None, True, True)])
    cat.clean()


def test_V2_388_BB_03(monkeypatch):
    c1, _c2 = _make_categories(
        monkeypatch,
        [(1, False, False), (2, False, False)],
    )
    c1.is_independent = True
    c1.clean()


def test_V2_388_BB_04(monkeypatch):
    (c1,) = _make_categories(monkeypatch, [(1, False, False)])
    c1.is_independent = True
    with pytest.raises(ValidationError) as exc:
        c1.clean()
    assert exc.value.messages == [
        "You need to keep at least one non-independent score category!"
    ]
