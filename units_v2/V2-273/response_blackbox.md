# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-273` (`CRUDView.form_handler`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_273_CRUDView_form_handler.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.object | P1: đối tượng hiện có (chế độ cập nhật); P2: None (chế độ tạo mới) | không có |
| Request (POST, FILES) | P1: request mang dữ liệu POST/FILES hợp lệ khiến form.is_valid() trả về True | P2: request mang dữ liệu khiến form.is_valid() trả về False |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-273-BB-01` | Phân hoạch | self.object: P2 (None); request: P1 (form hợp lệ) | Stub transaction.Atomic, self.get_form trả về form có is_valid() == True | CRUDView.form_handler(self_gia, request) | Gọi self.get_form(instance=None, data=request.POST, files=request.FILES) và trả về self.form_valid(form) | Đúng như kết quả mong đợi | **Pass** |
| `V2-273-BB-02` | Phân hoạch | self.object: P1 (object); request: P2 (form không hợp lệ) | Stub transaction.Atomic, self.get_form trả về form có is_valid() == False | CRUDView.form_handler(self_gia, request) | Gọi self.get_form(instance=obj, data=request.POST, files=request.FILES) và trả về self.form_invalid(form) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_273_CRUDView_form_handler.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_273_CRUDView_form_handler.py
"""V2-273 (CRUDView.form_handler) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.object, request (POST, FILES)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from django.db import transaction

from pretalx.common.views.generic import CRUDView

def _stub_atomic(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *args: False)

def test_V2_273_BB_01_valid_form_create_calls_form_valid(monkeypatch):
    _stub_atomic(monkeypatch)
    form = MagicMock()
    form.is_valid.return_value = True
    valid_resp = SimpleNamespace(status="valid")

    view = SimpleNamespace(
        object=None,
        get_form=MagicMock(return_value=form),
        form_valid=MagicMock(return_value=valid_resp),
        form_invalid=MagicMock(),
    )
    request = SimpleNamespace(POST={"name": "Talk"}, FILES={"file": "f"})

    result = CRUDView.form_handler(view, request)
    assert result is valid_resp
    view.get_form.assert_called_once_with(
        instance=None, data=request.POST, files=request.FILES
    )
    view.form_valid.assert_called_once_with(form)
    view.form_invalid.assert_not_called()

def test_V2_273_BB_02_invalid_form_update_calls_form_invalid(monkeypatch):
    _stub_atomic(monkeypatch)
    form = MagicMock()
    form.is_valid.return_value = False
    invalid_resp = SimpleNamespace(status="invalid")
    existing_obj = SimpleNamespace(pk=7)

    view = SimpleNamespace(
        object=existing_obj,
        get_form=MagicMock(return_value=form),
        form_valid=MagicMock(),
        form_invalid=MagicMock(return_value=invalid_resp),
    )
    request = SimpleNamespace(POST={"name": ""}, FILES={})

    result = CRUDView.form_handler(view, request)
    assert result is invalid_resp
    view.get_form.assert_called_once_with(
        instance=existing_obj, data=request.POST, files=request.FILES
    )
    view.form_invalid.assert_called_once_with(form)
    view.form_valid.assert_not_called()
```
