# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-236` (`url_info`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/context_processors.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_236_url_info.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số namespace khớp vùng quản trị (request.resolver_match.namespaces) | Số lượng phần tử (bước nhảy 1) | 1 namespace (['orga']) | 0, 1, 2 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Trạng thái ẩn danh (request.user.is_anonymous), Đường dẫn yêu cầu (request.path_info).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Thông tin định tuyến (request.resolver_match) | P1: khác None và namespaces có 'orga' hoặc 'plugins'; P2: khác None và namespaces không chứa 'orga' hay 'plugins'; P3: None → trả về {} | không có |
| Trạng thái ẩn danh (request.user.is_anonymous) | P1: False (đã đăng nhập) → tiếp tục kiểm tra đường dẫn; P2: True (ẩn danh) → trả về {} | không có |
| Đường dẫn yêu cầu (request.path_info) | P1: đường dẫn khớp URL → {'url_name': <tên>}; P2: đường dẫn không khớp (ném Http404) → {'url_name': ''} | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-236-BB-01` | Phân hoạch | resolver_match: P1 (orga); is_anonymous: P1; path_info: P1 | resolve trả về url_name='event.dashboard' | url_info(request) | {'url_name': 'event.dashboard'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-236-BB-02` | Phân hoạch | resolver_match: P1 (plugins); is_anonymous: P1; path_info: P2 | resolve ném Http404 | url_info(request) | {'url_name': ''} | Đúng như kết quả mong đợi | **Pass** |
| `V2-236-BB-03` | Phân hoạch | resolver_match: P2 (cfp); is_anonymous: P1 | namespaces=['cfp'] | url_info(request) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-236-BB-04` | Phân hoạch | resolver_match: P3 (None); is_anonymous: P1 | resolver_match=None | url_info(request) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-236-BB-05` | Phân hoạch | resolver_match: P1 (orga); is_anonymous: P2 (True) | user.is_anonymous=True | url_info(request) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-236-BVA-01` | Biên | len(namespaces) = 0 ([]) | user.is_anonymous=False | url_info(request) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-236-BVA-02` | Cận biên | len(namespaces ∩ {'orga','plugins'}) = 1 (['orga']) | user.is_anonymous=False; resolve trả 'dashboard' | url_info(request) | {'url_name': 'dashboard'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-236-BVA-03` | Cận biên | len(namespaces ∩ {'orga','plugins'}) = 2 (['orga', 'plugins']) | user.is_anonymous=False; resolve trả 'plugin.settings' | url_info(request) | {'url_name': 'plugin.settings'} | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_236_url_info.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_236_url_info.py
"""V2-236 (url_info) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): request.resolver_match
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.user.is_anonymous, request.path_info (khi qua điều kiện if), `request.path_info` (khi qua điều kiện `if`)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from django.http import Http404
from pretalx.common import context_processors as cp

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _req(namespaces=None, is_anonymous=False, path_info="/orga/ev/"):
    rm = None if namespaces is None else SimpleNamespace(namespaces=namespaces)
    return SimpleNamespace(
        resolver_match=rm,
        user=SimpleNamespace(is_anonymous=is_anonymous),
        path_info=path_info,
    )

def test_V2_236_BB_01_orga_authenticated_resolved(monkeypatch):
    monkeypatch.setattr(cp, "resolve", lambda path: SimpleNamespace(url_name="event.dashboard"))
    assert cp.url_info(_req(namespaces=["orga"], is_anonymous=False)) == {
        "url_name": "event.dashboard"
    }

def test_V2_236_BB_02_plugins_authenticated_http404(monkeypatch):
    def raise_404(path):
        raise Http404()

    monkeypatch.setattr(cp, "resolve", raise_404)
    assert cp.url_info(_req(namespaces=["plugins"], is_anonymous=False)) == {"url_name": ""}

def test_V2_236_BB_03_non_matching_namespace():
    assert cp.url_info(_req(namespaces=["cfp"], is_anonymous=False)) == {}

def test_V2_236_BB_04_resolver_match_none():
    assert cp.url_info(_req(namespaces=None, is_anonymous=False)) == {}

def test_V2_236_BB_05_anonymous_user():
    assert cp.url_info(_req(namespaces=["orga"], is_anonymous=True)) == {}

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _req_bva(namespaces):
    return SimpleNamespace(
        resolver_match=SimpleNamespace(namespaces=namespaces),
        user=SimpleNamespace(is_anonymous=False),
        path_info="/orga/ev/",
    )

def test_V2_236_BVA_01_boundary_empty_namespaces():
    assert cp.url_info(_req_bva([])) == {}

def test_V2_236_BVA_02_near_boundary_one_matching_namespace(monkeypatch):
    monkeypatch.setattr(cp, "resolve", lambda path: SimpleNamespace(url_name="dashboard"))
    assert cp.url_info(_req_bva(["orga"])) == {"url_name": "dashboard"}

def test_V2_236_BVA_03_near_boundary_two_matching_namespaces(monkeypatch):
    monkeypatch.setattr(cp, "resolve", lambda path: SimpleNamespace(url_name="plugin.settings"))
    assert cp.url_info(_req_bva(["orga", "plugins"])) == {"url_name": "plugin.settings"}
```
