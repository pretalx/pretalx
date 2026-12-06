# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-151` (`default_activitylog_object_link`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/log.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_151_default_activitylog_object_link.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Activitylog.content_object | P1: None/falsy → trả về None; P2: truthy → gọi activitylog_object_parts | — |
| (text, url, link_text) từ activitylog_object_parts | P1: có text và url; P2: text="" và có url; P3: url="" và (text hoặc link_text.strip() không rỗng); P4: text="", url="", link_text rỗng/khoảng trắng → None | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-151-BB-01` | Phân hoạch | content_object: P1 (None) | activitylog.content_object = None | default_activitylog_object_link(None, al) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-151-BB-02` | Phân hoạch | content_object: P2; parts: P1 (có text và url) | activitylog_object_parts trả về ("Proposal", "/orga/sub/1", "My Talk") | default_activitylog_object_link(None, al) | Proposal <a href="/orga/sub/1">My Talk</a> | Đúng như kết quả mong đợi | **Pass** |
| `V2-151-BB-03` | Phân hoạch | content_object: P2; parts: P2 (text="", có url) | activitylog_object_parts trả về ("", "/orga/u/1", "Alice") | default_activitylog_object_link(None, al) | <a href="/orga/u/1">Alice</a> | Đúng như kết quả mong đợi | **Pass** |
| `V2-151-BB-04` | Phân hoạch | content_object: P2; parts: P3 (url="", có text và link_text) | activitylog_object_parts trả về ("Room", "", "Hall A") | default_activitylog_object_link(None, al) | "Room Hall A" | Đúng như kết quả mong đợi | **Pass** |
| `V2-151-BB-05` | Phân hoạch | content_object: P2; parts: P4 (text="", url="", link_text="   ") | activitylog_object_parts trả về ("", "", "   ") | default_activitylog_object_link(None, al) | Trả về None | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_151_default_activitylog_object_link.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_151_default_activitylog_object_link.py
"""V2-151 (default_activitylog_object_link) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): activitylog.content_object, (text, url, link_text) từ activitylog_object_parts
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.common import log as log_mod

pytestmark = pytest.mark.unit

def test_V2_151_BB_01_no_content_object():
    al = SimpleNamespace(content_object=None)
    assert log_mod.default_activitylog_object_link(None, al) is None

def test_V2_151_BB_02_text_and_url(monkeypatch):
    monkeypatch.setattr(
        log_mod, "activitylog_object_parts", lambda _: ("Proposal", "/orga/sub/1", "My Talk")
    )
    al = SimpleNamespace(content_object=object())
    assert (
        log_mod.default_activitylog_object_link(None, al)
        == 'Proposal <a href="/orga/sub/1">My Talk</a>'
    )

def test_V2_151_BB_03_empty_text_with_url(monkeypatch):
    monkeypatch.setattr(
        log_mod, "activitylog_object_parts", lambda _: ("", "/orga/u/1", "Alice")
    )
    al = SimpleNamespace(content_object=object())
    assert log_mod.default_activitylog_object_link(None, al) == '<a href="/orga/u/1">Alice</a>'

def test_V2_151_BB_04_no_url_with_text_and_link_text(monkeypatch):
    monkeypatch.setattr(
        log_mod, "activitylog_object_parts", lambda _: ("Room", "", "Hall A")
    )
    al = SimpleNamespace(content_object=object())
    assert log_mod.default_activitylog_object_link(None, al) == "Room Hall A"

def test_V2_151_BB_05_blank_parts_returns_none(monkeypatch):
    monkeypatch.setattr(
        log_mod, "activitylog_object_parts", lambda _: ("", "", "   ")
    )
    al = SimpleNamespace(content_object=object())
    assert log_mod.default_activitylog_object_link(None, al) is None
```
