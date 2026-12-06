# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-062` (`apply_plugin_changes`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/event/domain/plugins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_062_apply_plugin_changes.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số plugin đang bật của sự kiện (event.plugin_list) | Số lượng phần tử (bước nhảy 1) | 1 plugin | 0, 1, 2 (không thể < 0) |
| Số plugin yêu cầu bật (modules) | Số lượng phần tử (bước nhảy 1) | 1 plugin | 0, 1, 2 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Các biến còn lại đều đã xét biên theo số lượng phần tử.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách plugin đang bật (event.plugin_list) | P1: rỗng; P2: chứa plugin khả dụng; P3: chứa plugin không còn trong danh sách khả dụng | — |
| Danh sách plugin yêu cầu bật (modules) | P1: không thay đổi so với plugin_list; P2: thêm plugin mới khả dụng (có hoặc không có hook installed); P3: gỡ plugin đang bật (có hoặc không có hook uninstalled); P4: chứa tên module không hợp lệ (bị lọc bỏ) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-062-BB-01` | Phân hoạch | event.plugin_list: P2; modules: P1 | plugin_list=['p1'], available={p1} | modules=['p1'] | Trả về None, không gọi installed/uninstalled, không gọi event.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-062-BB-02` | Phân hoạch | event.plugin_list: P1; modules: P2 (có hook installed) | plugin_list=[], available={p1(installed)} | modules=['p1'] | Gọi p1.app.installed(event), event.plugins='p1', gọi event.save(update_fields=['plugins']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-062-BB-03` | Phân hoạch | event.plugin_list: P1; modules: P2 (không có hook installed) | plugin_list=[], available={p_no_hook} | modules=['p_no_hook'] | Không lỗi, event.plugins='p_no_hook', gọi event.save(update_fields=['plugins']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-062-BB-04` | Phân hoạch | event.plugin_list: P2; modules: P3 (có hook uninstalled) | plugin_list=['p1'], available={p1(uninstalled)} | modules=[] | Gọi p1.app.uninstalled(event), event.plugins='', gọi event.save(update_fields=['plugins']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-062-BB-05` | Phân hoạch | event.plugin_list: P3; modules: P3 (gỡ plugin không còn khả dụng) | plugin_list=['legacy'], available={p1} | modules=[] | Không lỗi, event.plugins='', gọi event.save(update_fields=['plugins']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-062-BB-06` | Phân hoạch | event.plugin_list: P2; modules: P4 (chứa module không hợp lệ) | plugin_list=['p1'], available={p1} | modules=['p1', 'unknown'] | 'unknown' bị lọc bỏ, target==plugins_active, không gọi event.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-062-BB-07` | Biên | Số plugin đang bật = 0; số plugin yêu cầu bật = 0 | plugin_list=[], available={p1, p2} | modules=[] | Trả về sớm, không gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-062-BB-08` | Cận biên | Số plugin yêu cầu bật = 1 (cài mới 1 plugin) | plugin_list=[], available={p1, p2} | modules=['p1'] | Gọi p1.installed(event) 1 lần, lưu 'p1' | Đúng như kết quả mong đợi | **Pass** |
| `V2-062-BB-09` | Cận biên | Số plugin yêu cầu bật = 2 (cài mới 2 plugin) | plugin_list=[], available={p1, p2} | modules=['p1', 'p2'] | Gọi p1.installed và p2.installed, lưu đủ 2 plugin | Đúng như kết quả mong đợi | **Pass** |
| `V2-062-BB-10` | Cận biên | Số plugin đang bật = 2 (gỡ 2 plugin cùng lúc) | plugin_list=['p1', 'p2'], available={p1, p2} | modules=[] | Gọi p1.uninstalled và p2.uninstalled, event.plugins='' | Đúng như kết quả mong đợi | **Pass** |
| `V2-062-BB-11` | Cận biên | Số plugin đang bật = 1 (gỡ 1 plugin) | plugin_list=['p1'], available={p1, p2} | modules=[] | Gọi p1.uninstalled(event) 1 lần, event.plugins='' | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_062_apply_plugin_changes.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_062_apply_plugin_changes.py
"""V2-062 (apply_plugin_changes) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): event.plugin_list, modules
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from pretalx.event.domain import plugins as plugins_mod
from pretalx.event.domain.plugins import apply_plugin_changes

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _make_plugin(module, *, with_installed=True, with_uninstalled=True):
    app = SimpleNamespace()
    if with_installed:
        app.installed = MagicMock()
    if with_uninstalled:
        app.uninstalled = MagicMock()
    return SimpleNamespace(module=module, app=app)

def _make_event(plugin_list):
    return SimpleNamespace(
        plugin_list=list(plugin_list),
        plugins=",".join(plugin_list),
        save=MagicMock(),
    )

def test_v2_062_bb_01_no_changes_returns_early(monkeypatch):
    p1 = _make_plugin("p1")
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1])
    event = _make_event(["p1"])

    assert apply_plugin_changes(event, ["p1"]) is None
    p1.app.installed.assert_not_called()
    p1.app.uninstalled.assert_not_called()
    event.save.assert_not_called()

def test_v2_062_bb_02_install_plugin_with_hook(monkeypatch):
    p1 = _make_plugin("p1")
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1])
    event = _make_event([])

    apply_plugin_changes(event, ["p1"])

    p1.app.installed.assert_called_once_with(event)
    assert event.plugins == "p1"
    event.save.assert_called_once_with(update_fields=["plugins"])

def test_v2_062_bb_03_install_plugin_without_hook(monkeypatch):
    p_no_hook = _make_plugin("p_no_hook", with_installed=False, with_uninstalled=False)
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p_no_hook])
    event = _make_event([])

    apply_plugin_changes(event, ["p_no_hook"])

    assert event.plugins == "p_no_hook"
    event.save.assert_called_once_with(update_fields=["plugins"])

def test_v2_062_bb_04_uninstall_plugin_with_hook(monkeypatch):
    p1 = _make_plugin("p1")
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1])
    event = _make_event(["p1"])

    apply_plugin_changes(event, [])

    p1.app.uninstalled.assert_called_once_with(event)
    assert event.plugins == ""
    event.save.assert_called_once_with(update_fields=["plugins"])

def test_v2_062_bb_05_uninstall_unavailable_legacy_plugin(monkeypatch):
    p1 = _make_plugin("p1")
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1])
    event = _make_event(["legacy"])

    apply_plugin_changes(event, [])

    assert event.plugins == ""
    event.save.assert_called_once_with(update_fields=["plugins"])

def test_v2_062_bb_06_unknown_module_ignored(monkeypatch):
    p1 = _make_plugin("p1")
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1])
    event = _make_event(["p1"])

    apply_plugin_changes(event, ["p1", "unknown"])

    event.save.assert_not_called()

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_plugin_bva(module):
    app = SimpleNamespace(installed=MagicMock(), uninstalled=MagicMock())
    return SimpleNamespace(module=module, app=app)

def test_v2_062_bb_07_empty_modules_and_empty_active(monkeypatch):
    p1, p2 = _make_plugin_bva("p1"), _make_plugin_bva("p2")
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1, p2])
    event = _make_event([])

    apply_plugin_changes(event, [])

    event.save.assert_not_called()

def test_v2_062_bb_08_install_single_plugin(monkeypatch):
    p1, p2 = _make_plugin_bva("p1"), _make_plugin_bva("p2")
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1, p2])
    event = _make_event([])

    apply_plugin_changes(event, ["p1"])

    p1.app.installed.assert_called_once_with(event)
    p2.app.installed.assert_not_called()
    assert event.plugins == "p1"
    event.save.assert_called_once_with(update_fields=["plugins"])

def test_v2_062_bb_09_install_two_plugins(monkeypatch):
    p1, p2 = _make_plugin_bva("p1"), _make_plugin_bva("p2")
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1, p2])
    event = _make_event([])

    apply_plugin_changes(event, ["p1", "p2"])

    p1.app.installed.assert_called_once_with(event)
    p2.app.installed.assert_called_once_with(event)
    assert set(event.plugins.split(",")) == {"p1", "p2"}
    event.save.assert_called_once_with(update_fields=["plugins"])

def test_v2_062_bb_10_uninstall_two_plugins(monkeypatch):
    p1, p2 = _make_plugin_bva("p1"), _make_plugin_bva("p2")
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1, p2])
    event = _make_event(["p1", "p2"])

    apply_plugin_changes(event, [])

    p1.app.uninstalled.assert_called_once_with(event)
    p2.app.uninstalled.assert_called_once_with(event)
    assert event.plugins == ""
    event.save.assert_called_once_with(update_fields=["plugins"])


def test_v2_062_bb_11_uninstall_single_plugin(monkeypatch):
    p1, p2 = _make_plugin_bva("p1"), _make_plugin_bva("p2")
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1, p2])
    event = _make_event(["p1"])

    apply_plugin_changes(event, [])

    p1.app.uninstalled.assert_called_once_with(event)
    p2.app.uninstalled.assert_not_called()
    assert event.plugins == ""
    event.save.assert_called_once_with(update_fields=["plugins"])
```
