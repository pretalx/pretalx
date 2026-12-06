# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-292` (`BaseEventExtraLinkFormSet.get_queryset`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/event/interfaces/forms/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_292_BaseEventExtraLinkFormSet_get_queryset.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self._queryset (trạng thái cache trên self) | P1: chưa có thuộc tính _queryset → truy vấn super().get_queryset().filter(role=self.role) và lưu cache; P2: đã có thuộc tính _queryset → trả về trực tiếp cache, không gọi super().get_queryset() | không có |
| Self.role | P1: giá trị vai trò hợp lệ (ví dụ 'header', 'footer') → truyền vào filter(role=self.role) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-292-BB-01` | Phân hoạch | self._queryset: P1; self.role: P1 | obj chưa có _queryset, obj.role = 'header'; stub BaseInlineFormSet.get_queryset trả về base_qs | obj.get_queryset() | Gọi base_qs.filter(role='header'), gán kết quả vào obj._queryset và trả về kết quả đó | Đúng như kết quả mong đợi | **Pass** |
| `V2-292-BB-02` | Phân hoạch | self._queryset: P2; self.role: P1 | obj đã có obj._queryset = cached_qs, obj.role = 'footer'; stub BaseInlineFormSet.get_queryset theo dõi số lần gọi | obj.get_queryset() | Trả về đúng cached_qs; không gọi BaseInlineFormSet.get_queryset | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_292_BaseEventExtraLinkFormSet_get_queryset.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_292_BaseEventExtraLinkFormSet_get_queryset.py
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
```
