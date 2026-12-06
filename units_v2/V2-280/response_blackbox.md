# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-280` (`OrgaCRUDView.form_valid`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_280_OrgaCRUDView_form_valid.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.event | P1: có đối tượng sự kiện (truthy) → gán form.instance.event = self.request.event rồi gọi super().form_valid; P2: None (falsy) → bỏ qua gán event, gọi super().form_valid | không có |
| Form / **tham số bổ sung | P1: form hợp lệ có instance và có/không có kwargs → truyền nguyên vẹn tới super().form_valid | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-280-BB-01` | Phân hoạch | self.event: P1; form/kwargs: P1 | view.request.event = event_obj, form.instance.event = None, stub transaction.Atomic và super().form_valid | view.form_valid(form, extra=1) | form.instance.event is event_obj; trả về kết quả super().form_valid(form, extra=1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-280-BB-02` | Phân hoạch | self.event: P2; form/kwargs: P1 | view.request không có event (self.event = None), form.instance.event = 'unchanged', stub transaction.Atomic và super().form_valid | view.form_valid(form) | form.instance.event == 'unchanged' (không bị ghi đè); trả về kết quả super().form_valid(form) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_280_OrgaCRUDView_form_valid.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_280_OrgaCRUDView_form_valid.py
"""V2-280 (OrgaCRUDView.form_valid) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.event, form / **kwargs
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from django.db import transaction

from pretalx.common.views.generic import OrgaCRUDView

def _stub_atomic_and_super(monkeypatch, super_calls, sentinel):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: None)
    base_cls = next(
        cls for cls in OrgaCRUDView.__mro__[1:] if "form_valid" in cls.__dict__
    )

    def fake_super_form_valid(self, form, **kwargs):
        super_calls.append((form, kwargs))
        return sentinel

    monkeypatch.setattr(base_cls, "form_valid", fake_super_form_valid)

def test_V2_280_BB_01_sets_event_when_view_has_event(monkeypatch):
    super_calls = []
    sentinel = object()
    _stub_atomic_and_super(monkeypatch, super_calls, sentinel)

    event = SimpleNamespace(slug="conf-2026")
    view = OrgaCRUDView()
    view.request = SimpleNamespace(event=event)
    form = SimpleNamespace(instance=SimpleNamespace(event=None))

    result = view.form_valid(form, extra=1)

    assert form.instance.event is event
    assert result is sentinel
    assert super_calls == [(form, {"extra": 1})]

def test_V2_280_BB_02_does_not_set_event_when_view_has_no_event(monkeypatch):
    super_calls = []
    sentinel = object()
    _stub_atomic_and_super(monkeypatch, super_calls, sentinel)

    view = OrgaCRUDView()
    view.request = SimpleNamespace()
    form = SimpleNamespace(instance=SimpleNamespace(event="unchanged"))

    result = view.form_valid(form)

    assert form.instance.event == "unchanged"
    assert result is sentinel
    assert super_calls == [(form, {})]
```
