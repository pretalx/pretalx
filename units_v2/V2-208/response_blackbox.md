# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-208` (`is_public_and_versioned`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/agenda/views/widget.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_208_is_public_and_versioned.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Version | P1: "wip" (→ False); P2: chuỗi khác rỗng != "wip" (VD "v1"); P3: None hoặc "" (fallback sang request.GET.get("v")) | không có |
| Request.GET["v"] | P1: "wip" (→ False khi version falsy); P2: giá trị khác hoặc không có khóa "v" | không có |
| Request.event (trạng thái is_widget_visible) | P1: widget hiển thị công khai (True); P2: widget không hiển thị (False) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-208-BB-01` | Phân hoạch | version: P1 | stub is_widget_visible trả về True | is_public_and_versioned(req(GET={}), event, version="wip") | Trả về False, không gọi is_widget_visible | Đúng như kết quả mong đợi | **Pass** |
| `V2-208-BB-02` | Phân hoạch | version: P3; request.GET["v"]: P1 | stub is_widget_visible trả về True | is_public_and_versioned(req(GET={"v": "wip"}), event, version=None) | Trả về False, không gọi is_widget_visible | Đúng như kết quả mong đợi | **Pass** |
| `V2-208-BB-03` | Phân hoạch | version: P2; request.event: P1 | stub is_widget_visible trả về True | is_public_and_versioned(req(GET={"v": "wip"}), event, version="v1") | version ưu tiên hơn GET["v"]; gọi is_widget_visible(None, req.event) và trả về True | Đúng như kết quả mong đợi | **Pass** |
| `V2-208-BB-04` | Phân hoạch | version: P3; request.GET["v"]: P2; request.event: P2 | stub is_widget_visible trả về False | is_public_and_versioned(req(GET={}), event, version="") | Gọi is_widget_visible(None, req.event) và trả về False | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_208_is_public_and_versioned.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_208_is_public_and_versioned.py
"""V2-208 (is_public_and_versioned) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): version, request.GET["v"], request.event (trạng thái is_widget_visible)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from pretalx.agenda.views import widget as widget_views

from pretalx.agenda.views.widget import is_public_and_versioned

def test_V2_208_BB_01(monkeypatch):
    vis = MagicMock(return_value=True)
    monkeypatch.setattr(widget_views, "is_widget_visible", vis)
    req = SimpleNamespace(GET={}, event=object())

    assert is_public_and_versioned(req, req.event, version="wip") is False
    vis.assert_not_called()

def test_V2_208_BB_02(monkeypatch):
    vis = MagicMock(return_value=True)
    monkeypatch.setattr(widget_views, "is_widget_visible", vis)
    req = SimpleNamespace(GET={"v": "wip"}, event=object())

    assert is_public_and_versioned(req, req.event, version=None) is False
    vis.assert_not_called()

def test_V2_208_BB_03(monkeypatch):
    vis = MagicMock(return_value=True)
    monkeypatch.setattr(widget_views, "is_widget_visible", vis)
    req = SimpleNamespace(GET={"v": "wip"}, event=object())

    assert is_public_and_versioned(req, req.event, version="v1") is True
    vis.assert_called_once_with(None, req.event)

def test_V2_208_BB_04(monkeypatch):
    vis = MagicMock(return_value=False)
    monkeypatch.setattr(widget_views, "is_widget_visible", vis)
    req = SimpleNamespace(GET={}, event=object())

    assert is_public_and_versioned(req, req.event, version="") is False
    vis.assert_called_once_with(None, req.event)
```
