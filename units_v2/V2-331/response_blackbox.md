# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-331` (`AccessCodeView.get_form_kwargs`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/cfp.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_331_AccessCodeView_get_form_kwargs.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.request.GET.get("track") | P1: có giá trị khớp một Track trong self.request.event.tracks; P2: không có tham số "track" (None) hoặc chuỗi rỗng "" | P3: có giá trị nhưng không tồn tại Track khớp trong self.request.event.tracks (.first() trả None) |
| Tham số bổ sung từ super().get_form_kwargs() | P1: chưa có key "initial"; P2: đã có key "initial" chứa dữ liệu sẵn | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-331-BB-01` | Phân hoạch | GET["track"]: P1; kwargs: P1 | super().get_form_kwargs() trả {}; event.tracks.filter(pk="5").first() trả track_obj | request.GET = {"track": "5"}; view.get_form_kwargs() | Trả về {"initial": {"tracks": [track_obj]}} | Đúng như kết quả mong đợi | **Pass** |
| `V2-331-BB-02` | Phân hoạch | GET["track"]: P1; kwargs: P2 | super().get_form_kwargs() trả {"initial": {"code": "VIP"}}; event.tracks.filter(pk="5").first() trả track_obj | request.GET = {"track": "5"}; view.get_form_kwargs() | Trả về {"initial": {"code": "VIP", "tracks": [track_obj]}} | Đúng như kết quả mong đợi | **Pass** |
| `V2-331-BB-03` | Phân hoạch | GET["track"]: P2 (None) | super().get_form_kwargs() trả {"foo": "bar"} | request.GET = {}; view.get_form_kwargs() | Trả về {"foo": "bar"}, không gọi event.tracks.filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-331-BB-04` | Phân hoạch | GET["track"]: P2 ("") | super().get_form_kwargs() trả {"foo": "bar"} | request.GET = {"track": ""}; view.get_form_kwargs() | Trả về {"foo": "bar"}, không gọi event.tracks.filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-331-BB-05` | Phân hoạch | GET["track"]: P3 (không tồn tại) | super().get_form_kwargs() trả {}; event.tracks.filter(pk="999").first() trả None | request.GET = {"track": "999"}; view.get_form_kwargs() | Trả về {}, không thêm "initial" | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_331_AccessCodeView_get_form_kwargs.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_331_AccessCodeView_get_form_kwargs.py
"""V2-331 (AccessCodeView.get_form_kwargs) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.request.GET.get("track"), kwargs từ super().get_form_kwargs()
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.orga.views.cfp import AccessCodeView

pytestmark = pytest.mark.unit

def _make_view(get_params, track_result=None):
    view = AccessCodeView()
    filter_mock = MagicMock(return_value=SimpleNamespace(first=lambda: track_result))
    view.request = SimpleNamespace(
        GET=get_params,
        event=SimpleNamespace(tracks=SimpleNamespace(filter=filter_mock)),
    )
    return view, filter_mock

def test_v2_331_bb_01_valid_track_without_initial(monkeypatch):
    """V2-331-BB-01: GET['track'] khớp track hợp lệ, kwargs chưa có 'initial'."""
    track_obj = SimpleNamespace(pk=5, name="Main")
    view, filter_mock = _make_view({"track": "5"}, track_result=track_obj)
    monkeypatch.setattr(
        AccessCodeView.__mro__[1], "get_form_kwargs", lambda self: {}, raising=False
    )

    result = view.get_form_kwargs()

    assert result == {"initial": {"tracks": [track_obj]}}
    filter_mock.assert_called_once_with(pk="5")

def test_v2_331_bb_02_valid_track_preserves_existing_initial(monkeypatch):
    """V2-331-BB-02: GET['track'] khớp track hợp lệ, kwargs đã có 'initial'."""
    track_obj = SimpleNamespace(pk=5, name="Main")
    view, _ = _make_view({"track": "5"}, track_result=track_obj)
    monkeypatch.setattr(
        AccessCodeView.__mro__[1],
        "get_form_kwargs",
        lambda self: {"initial": {"code": "VIP"}},
        raising=False,
    )

    result = view.get_form_kwargs()

    assert result == {"initial": {"code": "VIP", "tracks": [track_obj]}}

def test_v2_331_bb_03_missing_track_param(monkeypatch):
    """V2-331-BB-03: GET không có tham số 'track'."""
    view, filter_mock = _make_view({})
    monkeypatch.setattr(
        AccessCodeView.__mro__[1],
        "get_form_kwargs",
        lambda self: {"foo": "bar"},
        raising=False,
    )

    result = view.get_form_kwargs()

    assert result == {"foo": "bar"}
    filter_mock.assert_not_called()

def test_v2_331_bb_04_empty_track_param(monkeypatch):
    """V2-331-BB-04: GET['track'] là chuỗi rỗng ''."""
    view, filter_mock = _make_view({"track": ""})
    monkeypatch.setattr(
        AccessCodeView.__mro__[1],
        "get_form_kwargs",
        lambda self: {"foo": "bar"},
        raising=False,
    )

    result = view.get_form_kwargs()

    assert result == {"foo": "bar"}
    filter_mock.assert_not_called()

def test_v2_331_bb_05_nonexistent_track_param(monkeypatch):
    """V2-331-BB-05: GET['track'] không khớp track nào trong event."""
    view, filter_mock = _make_view({"track": "999"}, track_result=None)
    monkeypatch.setattr(
        AccessCodeView.__mro__[1], "get_form_kwargs", lambda self: {}, raising=False
    )

    result = view.get_form_kwargs()

    assert result == {}
    filter_mock.assert_called_once_with(pk="999")
```
