# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-150` (`default_activitylog_display`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/log.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_150_default_activitylog_display.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Activitylog.action_type | P1: thuộc TEMPLATE_LOG_NAMES; P2: thuộc LOG_ALIASES; P3: thuộc LOG_NAMES trực tiếp; P4: không thuộc bảng nào → None | — |
| Activitylog.data (khi action_type thuộc TEMPLATE_LOG_NAMES) | P1: dict đủ placeholder → format; P2: dict thiếu placeholder → fallback; P3: không phải dict (None/list) → fallback | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-150-BB-01` | Phân hoạch | action_type: P1 (TEMPLATE_LOG_NAMES); data: P1 (dict đủ placeholder) | TEMPLATE_LOG_NAMES={"evt.del": "Event {name} ({slug}) deleted."} | default_activitylog_display(None, log(action_type="evt.del", data={"name": "Conf", "slug": "c26", "extra": 1})) | "Event Conf (c26) deleted." | Đúng như kết quả mong đợi | **Pass** |
| `V2-150-BB-02` | Phân hoạch | action_type: P1 (TEMPLATE_LOG_NAMES); data: P2 (dict thiếu placeholder) | TEMPLATE_LOG_NAMES={"evt.del": "Event {name} ({slug})"}, LOG_NAMES={"evt.del": "Fallback text"} | default_activitylog_display(None, log(action_type="evt.del", data={"name": "Conf"})) | "Fallback text" | Đúng như kết quả mong đợi | **Pass** |
| `V2-150-BB-03` | Phân hoạch | action_type: P1 (TEMPLATE_LOG_NAMES); data: P3 (None) | TEMPLATE_LOG_NAMES={"evt.del": "Event {name}"}, LOG_NAMES={} | default_activitylog_display(None, log(action_type="evt.del", data=None)) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-150-BB-04` | Phân hoạch | action_type: P2 (LOG_ALIASES) | LOG_ALIASES={"old.act": "new.act"}, LOG_NAMES={"new.act": "Aliased message"} | default_activitylog_display(None, log(action_type="old.act", data=None)) | "Aliased message" | Đúng như kết quả mong đợi | **Pass** |
| `V2-150-BB-05` | Phân hoạch | action_type: P3 (LOG_NAMES trực tiếp) | LOG_NAMES={"cfp.update": "CfP updated."} | default_activitylog_display(None, log(action_type="cfp.update", data=None)) | "CfP updated." | Đúng như kết quả mong đợi | **Pass** |
| `V2-150-BB-06` | Phân hoạch | action_type: P4 (không thuộc bảng nào) | action_type="unknown.action" | default_activitylog_display(None, log(action_type="unknown.action", data={})) | None | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_150_default_activitylog_display.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_150_default_activitylog_display.py
"""V2-150 (default_activitylog_display) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): activitylog.action_type, activitylog.data (khi action_type thuộc TEMPLATE_LOG_NAMES)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.common import log as log_mod

pytestmark = pytest.mark.unit

def _patch_tables(monkeypatch, templates=None, aliases=None, names=None):
    monkeypatch.setattr(log_mod, "TEMPLATE_LOG_NAMES", templates or {})
    monkeypatch.setattr(log_mod, "LOG_ALIASES", aliases or {})
    monkeypatch.setattr(log_mod, "LOG_NAMES", names or {})

def test_V2_150_BB_01_template_with_all_placeholders(monkeypatch):
    _patch_tables(monkeypatch, templates={"evt.del": "Event {name} ({slug}) deleted."})
    al = SimpleNamespace(
        action_type="evt.del",
        data={"name": "Conf", "slug": "c26", "extra": 1},
    )
    assert log_mod.default_activitylog_display(None, al) == "Event Conf (c26) deleted."

def test_V2_150_BB_02_template_missing_placeholder_falls_back(monkeypatch):
    _patch_tables(
        monkeypatch,
        templates={"evt.del": "Event {name} ({slug})"},
        names={"evt.del": "Fallback text"},
    )
    al = SimpleNamespace(action_type="evt.del", data={"name": "Conf"})
    assert log_mod.default_activitylog_display(None, al) == "Fallback text"

def test_V2_150_BB_03_template_non_dict_data_returns_none_without_fallback(monkeypatch):
    _patch_tables(monkeypatch, templates={"evt.del": "Event {name}"})
    al = SimpleNamespace(action_type="evt.del", data=None)
    assert log_mod.default_activitylog_display(None, al) is None

def test_V2_150_BB_04_alias_lookup(monkeypatch):
    _patch_tables(
        monkeypatch,
        aliases={"old.act": "new.act"},
        names={"new.act": "Aliased message"},
    )
    al = SimpleNamespace(action_type="old.act", data=None)
    assert log_mod.default_activitylog_display(None, al) == "Aliased message"

def test_V2_150_BB_05_direct_log_names(monkeypatch):
    _patch_tables(monkeypatch, names={"cfp.update": "CfP updated."})
    al = SimpleNamespace(action_type="cfp.update", data=None)
    assert log_mod.default_activitylog_display(None, al) == "CfP updated."

def test_V2_150_BB_06_unknown_action_type(monkeypatch):
    _patch_tables(monkeypatch)
    al = SimpleNamespace(action_type="unknown.action", data={})
    assert log_mod.default_activitylog_display(None, al) is None
```
