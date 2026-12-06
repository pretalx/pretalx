# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-328` (`SubmissionTypeView.delete_handler`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/cfp.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_328_SubmissionTypeView_delete_handler.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.object (trạng thái xóa được) | P1: có thể xóa (can_delete_submission_type -> True) và super().delete_handler thành công → trả về kết quả super().delete_handler; P2: không thể xóa (can_delete_submission_type -> False) → messages.error + self.delete_view | P3: can_delete_submission_type -> True nhưng super().delete_handler phát sinh ProtectedError (race condition) → messages.error + self.delete_view |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-328-BB-01` | Phân hoạch | self.object: P1 | can_delete_submission_type -> True; super().delete_handler -> ok_resp | view.delete_handler(request, pk=1) | Trả về ok_resp, không gọi messages.error, không gọi self.delete_view | Đúng như kết quả mong đợi | **Pass** |
| `V2-328-BB-02` | Phân hoạch | self.object: P2 | can_delete_submission_type -> False; self.delete_view -> err_resp | view.delete_handler(request, pk=1) | Gọi messages.error(request, ...) và trả về err_resp, không gọi super().delete_handler | Đúng như kết quả mong đợi | **Pass** |
| `V2-328-BB-03` | Phân hoạch | self.object: P3 | can_delete_submission_type -> True; super().delete_handler phát sinh ProtectedError | view.delete_handler(request, pk=1) | Bắt ProtectedError, gọi messages.error(request, ...) và trả về self.delete_view(request, pk=1) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_328_SubmissionTypeView_delete_handler.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_328_SubmissionTypeView_delete_handler.py
"""V2-328 (SubmissionTypeView.delete_handler) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.object (trạng thái xóa được)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from django.db.models.deletion import ProtectedError

from pretalx.orga.views import cfp as cfp_module

from pretalx.orga.views.cfp import SubmissionTypeView

def _parent_with_delete_handler():
    return next(
        cls for cls in SubmissionTypeView.__mro__[1:] if "delete_handler" in cls.__dict__
    )

def test_v2_328_bb_01_deletable_success(monkeypatch):
    monkeypatch.setattr(cfp_module, "can_delete_submission_type", MagicMock(return_value=True))
    msg_error = MagicMock()
    monkeypatch.setattr(cfp_module.messages, "error", msg_error)
    ok_resp = object()
    parent_handler = MagicMock(return_value=ok_resp)
    monkeypatch.setattr(_parent_with_delete_handler(), "delete_handler", parent_handler)

    view = SubmissionTypeView.__new__(SubmissionTypeView)
    view.object = SimpleNamespace(pk=1)
    view.delete_view = MagicMock()
    request = SimpleNamespace()

    result = view.delete_handler(request, pk=1)

    assert result is ok_resp
    parent_handler.assert_called_once_with(request, pk=1)
    msg_error.assert_not_called()
    view.delete_view.assert_not_called()

def test_v2_328_bb_02_not_deletable_shows_error(monkeypatch):
    monkeypatch.setattr(cfp_module, "can_delete_submission_type", MagicMock(return_value=False))
    msg_error = MagicMock()
    monkeypatch.setattr(cfp_module.messages, "error", msg_error)
    parent_handler = MagicMock()
    monkeypatch.setattr(_parent_with_delete_handler(), "delete_handler", parent_handler)

    err_resp = object()
    view = SubmissionTypeView.__new__(SubmissionTypeView)
    view.object = SimpleNamespace(pk=1)
    view.delete_view = MagicMock(return_value=err_resp)
    request = SimpleNamespace()

    result = view.delete_handler(request, pk=1)

    assert result is err_resp
    msg_error.assert_called_once()
    assert msg_error.call_args[0][0] is request
    view.delete_view.assert_called_once_with(request, pk=1)
    parent_handler.assert_not_called()

def test_v2_328_bb_03_protected_error_race_fallback(monkeypatch):
    monkeypatch.setattr(cfp_module, "can_delete_submission_type", MagicMock(return_value=True))
    msg_error = MagicMock()
    monkeypatch.setattr(cfp_module.messages, "error", msg_error)
    parent_handler = MagicMock(side_effect=ProtectedError("protected", set()))
    monkeypatch.setattr(_parent_with_delete_handler(), "delete_handler", parent_handler)

    err_resp = object()
    view = SubmissionTypeView.__new__(SubmissionTypeView)
    view.object = SimpleNamespace(pk=1)
    view.delete_view = MagicMock(return_value=err_resp)
    request = SimpleNamespace()

    result = view.delete_handler(request, pk=1)

    assert result is err_resp
    msg_error.assert_called_once()
    view.delete_view.assert_called_once_with(request, pk=1)
```
