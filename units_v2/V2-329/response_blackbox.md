# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-329` (`TrackView.delete_handler`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/cfp.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_329_TrackView_delete_handler.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.object (trạng thái can_delete_track(self.object)) | P1: can_delete_track(self.object) == True (track chưa gắn proposal, cho phép xóa) | P2: can_delete_track(self.object) == False (track đang gắn proposal, không thể xóa) |
| Trạng thái thực thi super().delete_handler (khi P1) | P1: xóa thành công, trả về response | P2: ném ProtectedError (race condition) |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-329-BB-01` | Phân hoạch | self.object: P2 (can_delete_track = False) | Stub can_delete_track trả False, stub messages.error và self.delete_view | view.delete_handler(request, pk=1) | Gọi messages.error(request, 'This track is in use in a proposal and cannot be deleted.'), không gọi super().delete_handler, trả về kết quả self.delete_view | Đúng như kết quả mong đợi | **Pass** |
| `V2-329-BB-02` | Phân hoạch | self.object: P1; super().delete_handler: P1 | Stub can_delete_track trả True, stub super().delete_handler trả response thành công | view.delete_handler(request, pk=1) | Gọi super().delete_handler(request, pk=1) và trả về response đó, không gọi messages.error | Đúng như kết quả mong đợi | **Pass** |
| `V2-329-BB-03` | Phân hoạch | self.object: P1; super().delete_handler: P2 (ProtectedError) | Stub can_delete_track trả True, stub super().delete_handler ném ProtectedError | view.delete_handler(request, pk=1) | Bắt ProtectedError, gọi messages.error(request, 'This track is in use in a proposal and cannot be deleted.') và trả về kết quả self.delete_view | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_329_TrackView_delete_handler.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_329_TrackView_delete_handler.py
"""V2-329 (TrackView.delete_handler) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.object (trạng thái can_delete_track(self.object)), Trạng thái thực thi super().delete_handler (khi P1)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from django.db.models.deletion import ProtectedError

from django.utils.translation import override

from pretalx.orga.views import cfp as cfp_views

from pretalx.orga.views.cfp import TrackView

pytestmark = pytest.mark.unit

def _make_view():
    view = TrackView()
    view.object = SimpleNamespace(pk=1, name="Track A")
    view.delete_view = MagicMock(return_value="DELETE_VIEW_RESPONSE")
    return view

def test_v2_329_bb_01_cannot_delete_track(monkeypatch):
    """V2-329-BB-01: can_delete_track trả False -> báo lỗi và gọi delete_view."""
    view = _make_view()
    request = SimpleNamespace()
    err_mock = MagicMock()
    super_mock = MagicMock(return_value="SUPER_RESPONSE")

    monkeypatch.setattr(cfp_views, "can_delete_track", lambda obj: False)
    monkeypatch.setattr(cfp_views.messages, "error", err_mock)
    monkeypatch.setattr(TrackView.__mro__[1], "delete_handler", super_mock, raising=False)

    with override("en"):
        res = view.delete_handler(request, pk=1)

    assert res == "DELETE_VIEW_RESPONSE"
    err_mock.assert_called_once()
    assert str(err_mock.call_args[0][1]) == (
        "This track is in use in a proposal and cannot be deleted."
    )
    view.delete_view.assert_called_once_with(request, pk=1)
    super_mock.assert_not_called()

def test_v2_329_bb_02_can_delete_track_success(monkeypatch):
    """V2-329-BB-02: can_delete_track trả True và super().delete_handler thành công."""
    view = _make_view()
    request = SimpleNamespace()
    err_mock = MagicMock()
    super_mock = MagicMock(return_value="SUPER_RESPONSE")

    monkeypatch.setattr(cfp_views, "can_delete_track", lambda obj: True)
    monkeypatch.setattr(cfp_views.messages, "error", err_mock)
    monkeypatch.setattr(TrackView.__mro__[1], "delete_handler", super_mock, raising=False)

    res = view.delete_handler(request, pk=1)

    assert res == "SUPER_RESPONSE"
    super_mock.assert_called_once_with(request, pk=1)
    err_mock.assert_not_called()
    view.delete_view.assert_not_called()

def test_v2_329_bb_03_can_delete_track_race_protected_error(monkeypatch):
    """V2-329-BB-03: can_delete_track trả True nhưng super().delete_handler ném ProtectedError."""
    view = _make_view()
    request = SimpleNamespace()
    err_mock = MagicMock()
    super_mock = MagicMock(side_effect=ProtectedError("in use", set()))

    monkeypatch.setattr(cfp_views, "can_delete_track", lambda obj: True)
    monkeypatch.setattr(cfp_views.messages, "error", err_mock)
    monkeypatch.setattr(TrackView.__mro__[1], "delete_handler", super_mock, raising=False)

    with override("en"):
        res = view.delete_handler(request, pk=1)

    assert res == "DELETE_VIEW_RESPONSE"
    err_mock.assert_called_once()
    assert str(err_mock.call_args[0][1]) == (
        "This track is in use in a proposal and cannot be deleted."
    )
    view.delete_view.assert_called_once_with(request, pk=1)
```
