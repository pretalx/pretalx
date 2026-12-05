"""V2-292 (BaseEventExtraLinkFormSet.get_queryset) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self._queryset (trạng thái cache trên self), self.role
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from unittest.mock import MagicMock

from django import forms

from pretalx.event.interfaces.forms.event import BaseEventExtraLinkFormSet

def test_V2_292_BB_01_get_queryset_uncached(monkeypatch):
    """V2-292-BB-01: chưa có _queryset -> gọi super().get_queryset().filter(role=self.role)."""
    filtered_qs = object()
    base_qs = MagicMock()
    base_qs.filter.return_value = filtered_qs
    super_mock = MagicMock(return_value=base_qs)
    monkeypatch.setattr(forms.BaseInlineFormSet, "get_queryset", super_mock)

    formset = BaseEventExtraLinkFormSet.__new__(BaseEventExtraLinkFormSet)
    formset.role = "header"

    result = formset.get_queryset()

    assert result is filtered_qs
    assert formset._queryset is filtered_qs
    super_mock.assert_called_once_with()
    base_qs.filter.assert_called_once_with(role="header")

def test_V2_292_BB_02_get_queryset_cached(monkeypatch):
    """V2-292-BB-02: đã có _queryset -> trả về cache ngay, không gọi super()."""
    super_mock = MagicMock()
    monkeypatch.setattr(forms.BaseInlineFormSet, "get_queryset", super_mock)

    cached_qs = object()
    formset = BaseEventExtraLinkFormSet.__new__(BaseEventExtraLinkFormSet)
    formset.role = "footer"
    formset._queryset = cached_qs

    result = formset.get_queryset()

    assert result is cached_qs
    super_mock.assert_not_called()
