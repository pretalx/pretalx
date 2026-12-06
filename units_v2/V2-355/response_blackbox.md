# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-355` (`Anonymise.get_context_data`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_355_Anonymise_get_context_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.next_unanonymised | P1: falsy (None) → submit_buttons có 1 nút (save); P2: truthy (có submission tiếp theo) → submit_buttons có 2 nút (save, next) | không có |
| **tham số bổ sung | P1: rỗng {}; P2: có cặp key-value chuyển tiếp sang super().get_context_data(**kwargs) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-355-BB-01` | Phân hoạch | self.next_unanonymised: P1; **kwargs: P1 | super().get_context_data được stub trả về {} | self.next_unanonymised=None, kwargs={} | context["submit_buttons"] có 1 phần tử: Button(name="action", value="save") | Đúng như kết quả mong đợi | **Pass** |
| `V2-355-BB-02` | Phân hoạch | self.next_unanonymised: P2; **kwargs: P2 | super().get_context_data được stub trả về dict(kwargs) | self.next_unanonymised=SimpleNamespace(pk=7), kwargs={"extra": "val"} | context["extra"] == "val", context["submit_buttons"] có 2 phần tử: save và next (color="secondary", label chứa "Save and go to next unanonymised") | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_355_Anonymise_get_context_data.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_355_Anonymise_get_context_data.py
"""V2-355 (Anonymise.get_context_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.next_unanonymised, **kwargs
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.common.ui import Button

from pretalx.orga.views.submission import Anonymise

pytestmark = pytest.mark.unit

def _make_view(next_unanonymised):
    view = object.__new__(Anonymise)
    view.__dict__["next_unanonymised"] = next_unanonymised
    return view

def test_V2_355_BB_01(monkeypatch):
    base_cls = Anonymise.__bases__[0]
    monkeypatch.setattr(base_cls, "get_context_data", lambda self, **kw: dict(kw), raising=False)

    view = _make_view(next_unanonymised=None)
    ctx = view.get_context_data()

    assert len(ctx["submit_buttons"]) == 1
    btn = ctx["submit_buttons"][0]
    assert isinstance(btn, Button)
    assert btn.name == "action"
    assert btn.value == "save"

def test_V2_355_BB_02(monkeypatch):
    base_cls = Anonymise.__bases__[0]
    monkeypatch.setattr(base_cls, "get_context_data", lambda self, **kw: dict(kw), raising=False)

    view = _make_view(next_unanonymised=SimpleNamespace(pk=7))
    ctx = view.get_context_data(extra="val")

    assert ctx["extra"] == "val"
    assert len(ctx["submit_buttons"]) == 2
    save_btn, next_btn = ctx["submit_buttons"]
    assert save_btn.name == "action" and save_btn.value == "save"
    assert next_btn.name == "action" and next_btn.value == "next"
    assert next_btn.color == "secondary"
    assert "Save and go to next unanonymised" in str(next_btn.label)
```
