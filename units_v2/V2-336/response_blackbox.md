# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-336` (`EventWizard.post`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_336_EventWizard_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.storage.get_step_data("localisation") và giá trị <prefix>-timezone | P1: dict có <prefix>-timezone là tên múi giờ hợp lệ (vd "Europe/Berlin"); P2: None, dict không có key, hoặc <prefix>-timezone rỗng "" | P3: <prefix>-timezone không hợp lệ gây KeyError (ZoneInfoNotFoundError) hoặc ValueError khi kích hoạt |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-336-BB-01` | Phân hoạch | storage["localisation"]: P1 (múi giờ hợp lệ) | get_form_prefix("localisation") trả "localisation", get_step_data("localisation") trả {"localisation-timezone": "Europe/Berlin"} | view.post(request) | Gọi timezone.activate("Europe/Berlin") và trả về kết quả super().post(request) | Đúng như kết quả mong đợi | **Pass** |
| `V2-336-BB-02` | Phân hoạch | storage["localisation"]: P3 (KeyError) | get_step_data("localisation") trả {"localisation-timezone": "Invalid/Zone"} khiến timezone.activate ném KeyError | view.post(request) | Nuốt KeyError, không ném ngoại lệ, trả về kết quả super().post(request) | Đúng như kết quả mong đợi | **Pass** |
| `V2-336-BB-03` | Phân hoạch | storage["localisation"]: P3 (ValueError) | get_step_data("localisation") trả {"localisation-timezone": "bad-tz"} khiến timezone.activate ném ValueError | view.post(request) | Nuốt ValueError, không ném ngoại lệ, trả về kết quả super().post(request) | Đúng như kết quả mong đợi | **Pass** |
| `V2-336-BB-04` | Phân hoạch | storage["localisation"]: P2 (None) | get_step_data("localisation") trả None | view.post(request) | Không gọi timezone.activate, trả về kết quả super().post(request) | Đúng như kết quả mong đợi | **Pass** |
| `V2-336-BB-05` | Phân hoạch | storage["localisation"]: P2 (chuỗi rỗng "") | get_step_data("localisation") trả {"localisation-timezone": ""} | view.post(request) | Không gọi timezone.activate, trả về kết quả super().post(request) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_336_EventWizard_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_336_EventWizard_post.py
"""V2-336 (EventWizard.post) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.storage.get_step_data("localisation") và giá trị <prefix>-timezone
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.orga.views import event as event_views

from pretalx.orga.views.event import EventWizard

pytestmark = pytest.mark.unit

def _make_view(step_data):
    view = EventWizard()
    view.storage = SimpleNamespace(get_step_data=lambda step: step_data)
    view.get_form_prefix = lambda step: step
    return view

def test_v2_336_bb_01_valid_timezone(monkeypatch):
    """V2-336-BB-01: stored có timezone hợp lệ -> gọi timezone.activate và super().post."""
    view = _make_view({"localisation-timezone": "Europe/Berlin"})
    activate_mock = MagicMock()
    super_mock = MagicMock(return_value="SUPER_POST")

    monkeypatch.setattr(event_views.timezone, "activate", activate_mock)
    monkeypatch.setattr(EventWizard.__mro__[1], "post", super_mock, raising=False)

    req = SimpleNamespace()
    assert view.post(req) == "SUPER_POST"
    activate_mock.assert_called_once_with("Europe/Berlin")
    super_mock.assert_called_once_with(req)

def test_v2_336_bb_02_invalid_timezone_key_error_suppressed(monkeypatch):
    """V2-336-BB-02: timezone.activate ném KeyError -> bị suppress, vẫn gọi super().post."""
    view = _make_view({"localisation-timezone": "Invalid/Zone"})
    activate_mock = MagicMock(side_effect=KeyError("Invalid/Zone"))
    super_mock = MagicMock(return_value="SUPER_POST")

    monkeypatch.setattr(event_views.timezone, "activate", activate_mock)
    monkeypatch.setattr(EventWizard.__mro__[1], "post", super_mock, raising=False)

    req = SimpleNamespace()
    assert view.post(req) == "SUPER_POST"
    activate_mock.assert_called_once_with("Invalid/Zone")
    super_mock.assert_called_once_with(req)

def test_v2_336_bb_03_invalid_timezone_value_error_suppressed(monkeypatch):
    """V2-336-BB-03: timezone.activate ném ValueError -> bị suppress, vẫn gọi super().post."""
    view = _make_view({"localisation-timezone": "bad-tz"})
    activate_mock = MagicMock(side_effect=ValueError("bad tz"))
    super_mock = MagicMock(return_value="SUPER_POST")

    monkeypatch.setattr(event_views.timezone, "activate", activate_mock)
    monkeypatch.setattr(EventWizard.__mro__[1], "post", super_mock, raising=False)

    req = SimpleNamespace()
    assert view.post(req) == "SUPER_POST"
    activate_mock.assert_called_once_with("bad-tz")
    super_mock.assert_called_once_with(req)

def test_v2_336_bb_04_step_data_none(monkeypatch):
    """V2-336-BB-04: get_step_data('localisation') trả None -> không gọi timezone.activate."""
    view = _make_view(None)
    activate_mock = MagicMock()
    super_mock = MagicMock(return_value="SUPER_POST")

    monkeypatch.setattr(event_views.timezone, "activate", activate_mock)
    monkeypatch.setattr(EventWizard.__mro__[1], "post", super_mock, raising=False)

    req = SimpleNamespace()
    assert view.post(req) == "SUPER_POST"
    activate_mock.assert_not_called()
    super_mock.assert_called_once_with(req)

def test_v2_336_bb_05_empty_timezone_string(monkeypatch):
    """V2-336-BB-05: timezone là chuỗi rỗng '' -> không gọi timezone.activate."""
    view = _make_view({"localisation-timezone": ""})
    activate_mock = MagicMock()
    super_mock = MagicMock(return_value="SUPER_POST")

    monkeypatch.setattr(event_views.timezone, "activate", activate_mock)
    monkeypatch.setattr(EventWizard.__mro__[1], "post", super_mock, raising=False)

    req = SimpleNamespace()
    assert view.post(req) == "SUPER_POST"
    activate_mock.assert_not_called()
    super_mock.assert_called_once_with(req)
```
