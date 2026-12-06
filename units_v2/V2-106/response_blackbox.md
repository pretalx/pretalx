# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-106` (`get_all_plugins`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/plugins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_106_get_all_plugins.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Danh sách ứng dụng đã cài (`apps.get_app_configs()`) | Số lượng phần tử (bước nhảy 1) | 3 ứng dụng | `0` (biên rỗng, không thể < 0), `1` (cận biên `0+1`), `2` (cận biên `0+2`) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Sự kiện lọc (`event`), Danh sách plugin nổi bật (`settings.HIGHLIGHTED_PLUGINS`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Sự kiện lọc (`event`) | P1: None; P2: đối tượng event (truthy) | — |
| Danh sách ứng dụng đã cài (`apps.get_app_configs()`) | P1: rỗng []; P2: app không có PretalxPluginMeta; P3: app có PretalxPluginMeta không có is_available; P4: app có is_available(event)=True; P5: app có is_available(event)=False | — |
| Danh sách plugin nổi bật (`settings.HIGHLIGHTED_PLUGINS`) | P1: không chứa app.name; P2: chứa app.name | — |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-106-BB-01` | Phân hoạch | apps: P1 ([]); event: P1 (None) | HIGHLIGHTED_PLUGINS=[] | get_all_plugins() | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-106-BB-02` | Phân hoạch | apps: P2 (không có PretalxPluginMeta) | 1 app thường không có PretalxPluginMeta | get_all_plugins() | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-106-BB-03` | Phân hoạch | apps: P3 (có PretalxPluginMeta); HIGHLIGHTED_PLUGINS: P1 & P2; event: P1 | 2 plugin: 'Zeta' (highlighted) và 'Alpha' (không highlighted) | get_all_plugins(event=None) | Trả về [Zeta, Alpha] (highlighted đứng trước); gán đúng module, app, highlighted | Đúng như kết quả mong đợi | **Pass** |
| `V2-106-BB-04` | Phân hoạch | event: P2; apps: P4 (is_available=True) & P5 (is_available=False) | 2 plugin có is_available: p_ok trả về True, p_no trả về False | get_all_plugins(event=ev) | Chỉ trả về [p_ok.PretalxPluginMeta], lọc bỏ p_no | Đúng như kết quả mong đợi | **Pass** |
| `V2-106-BB-05` | Phân hoạch | event: P1 (None); apps: P5 (is_available trả về False) | Plugin có is_available=lambda e: False nhưng gọi event=None | get_all_plugins(event=None) | Không gọi is_available; vẫn trả về [meta] | Đúng như kết quả mong đợi | **Pass** |
| `V2-106-BVA-01` | Biên | len(app_configs) = 0 | apps.get_app_configs() trả về [] | get_all_plugins() | Vòng lặp 0 lần; trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-106-BVA-02` | Cận biên | len(app_configs) = 1 | 1 plugin 'pretalx Alpha' | get_all_plugins() | Vòng lặp 1 lần; trả về [Alpha] | Đúng như kết quả mong đợi | **Pass** |
| `V2-106-BVA-03` | Cận biên | len(app_configs) = 2 | 2 plugin 'Beta' và 'pretalx Alpha' (cùng không highlighted) | get_all_plugins() | Vòng lặp 2 lần; sắp xếp trả về [pretalx Alpha, Beta] | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_106_get_all_plugins.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_106_get_all_plugins.py
"""V2-106 (get_all_plugins) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): apps.get_app_configs()
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): event, settings.HIGHLIGHTED_PLUGINS
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.common import plugins as mod

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _make_plugin_app(name, plugin_name, is_available=None):
    meta = SimpleNamespace(name=plugin_name)
    attrs = {"name": name, "PretalxPluginMeta": meta}
    if is_available is not None:
        attrs["is_available"] = is_available
    return SimpleNamespace(**attrs)

def test_V2_106_BB_01_no_apps(settings, monkeypatch):
    settings.HIGHLIGHTED_PLUGINS = []
    monkeypatch.setattr(mod.apps, "get_app_configs", lambda: [])
    assert mod.get_all_plugins() == []

def test_V2_106_BB_02_app_without_plugin_meta(settings, monkeypatch):
    settings.HIGHLIGHTED_PLUGINS = []
    regular_app = SimpleNamespace(name="django.contrib.admin")
    monkeypatch.setattr(mod.apps, "get_app_configs", lambda: [regular_app])
    assert mod.get_all_plugins() == []

def test_V2_106_BB_03_highlighted_sorted_first_and_attributes_set(settings, monkeypatch):
    settings.HIGHLIGHTED_PLUGINS = ["pkg.zeta"]
    app_alpha = _make_plugin_app("pkg.alpha", "Alpha")
    app_zeta = _make_plugin_app("pkg.zeta", "Zeta")
    monkeypatch.setattr(mod.apps, "get_app_configs", lambda: [app_alpha, app_zeta])

    result = mod.get_all_plugins(event=None)
    assert [m.name for m in result] == ["Zeta", "Alpha"]
    assert result[0].highlighted is True
    assert result[0].module == "pkg.zeta"
    assert result[0].app is app_zeta
    assert result[1].highlighted is False

def test_V2_106_BB_04_event_filters_unavailable_plugins(settings, monkeypatch):
    settings.HIGHLIGHTED_PLUGINS = []
    ev = SimpleNamespace(slug="conf")
    app_ok = _make_plugin_app("pkg.ok", "Ok", is_available=lambda e: e is ev)
    app_no = _make_plugin_app("pkg.no", "No", is_available=lambda e: False)
    monkeypatch.setattr(mod.apps, "get_app_configs", lambda: [app_ok, app_no])

    result = mod.get_all_plugins(event=ev)
    assert result == [app_ok.PretalxPluginMeta]

def test_V2_106_BB_05_event_none_does_not_call_is_available(settings, monkeypatch):
    settings.HIGHLIGHTED_PLUGINS = []
    called = []
    app_p = _make_plugin_app(
        "pkg.p", "Plugin", is_available=lambda e: called.append(e) or False
    )
    monkeypatch.setattr(mod.apps, "get_app_configs", lambda: [app_p])

    result = mod.get_all_plugins(event=None)
    assert result == [app_p.PretalxPluginMeta]
    assert called == []

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_plugin_app_bva(name, plugin_name):
    return SimpleNamespace(name=name, PretalxPluginMeta=SimpleNamespace(name=plugin_name))

def test_V2_106_BVA_01_zero_apps(settings, monkeypatch):
    settings.HIGHLIGHTED_PLUGINS = []
    monkeypatch.setattr(mod.apps, "get_app_configs", lambda: [])
    assert mod.get_all_plugins() == []

def test_V2_106_BVA_02_one_app(settings, monkeypatch):
    settings.HIGHLIGHTED_PLUGINS = []
    a1 = _make_plugin_app_bva("pkg.a", "pretalx Alpha")
    monkeypatch.setattr(mod.apps, "get_app_configs", lambda: [a1])
    assert mod.get_all_plugins() == [a1.PretalxPluginMeta]

def test_V2_106_BVA_03_two_apps_sorted_by_name(settings, monkeypatch):
    settings.HIGHLIGHTED_PLUGINS = []
    a_beta = _make_plugin_app_bva("pkg.b", "Beta")
    a_alpha = _make_plugin_app_bva("pkg.a", "pretalx Alpha")
    monkeypatch.setattr(mod.apps, "get_app_configs", lambda: [a_beta, a_alpha])
    result = mod.get_all_plugins()
    assert [m.name for m in result] == ["pretalx Alpha", "Beta"]
```
