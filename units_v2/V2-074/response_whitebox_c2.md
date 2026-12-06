# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-074` (`settings_snapshot`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/log.py` (dòng 152–174)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_074_settings_snapshot.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 15`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-074-WB-01 | `START → 1 → 2 → 3 → 4 → 5 → 2 → 8 → 9 → 8 → 10 → EXIT ; START → 1 → 2 → 3 → 7 → 2 → 8 → 9 → 8 → 10 → EXIT ; START → 1 → 2 → 3 → 4 → 6 → 2 → 8 → 9 → 8 → 10 → EXIT` | L155→L156 (lặp); L155→L168 (thoát vòng lặp); L157→L158 (Đúng); L157→L165 (Sai); L160→L161 (Đúng); L160→L163 (Sai); L168→L169 (lặp); L168→L174 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-074-WB-01 | P1 | `test_settings_snapshot_handles_json_defaults_and_hierarkey` | obj = SimpleNamespace(locales=['en'], settings=SimpleNamespace(custom_flag='yes'), get_in…; snapshot = log_mod.settings_snapshot(obj, SettingsForm) | assert snapshot['display_settings.existing'] == 'dark'; assert snapshot['display_settings.missing'] == 'default-val'; assert snapshot['empty_json.from_none'] == 'none-default' (+3 assert) | L155→L156 (lặp); L155→L168 (thoát vòng lặp); L157→L158 (Đúng); L157→L165 (Sai); L160→L161 (Đúng); L160→L163 (Sai); L168→L169 (lặp); L168→L174 (thoát vòng lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_074_settings_snapshot.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_074_settings_snapshot.py
# U116 (settings_snapshot) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import FieldDoesNotExist
from django.db.models import CharField, ForeignKey, ManyToManyField
from django.db.models.fields.related import ManyToOneRel
from pretalx.common import log as log_mod


pytestmark = pytest.mark.unit


def test_settings_snapshot_handles_json_defaults_and_hierarkey(monkeypatch):
    class SettingsForm:
        class Meta:
            json_fields = {
                "existing": "display_settings",
                "missing": "display_settings",
                "from_none": "empty_json",
            }
            hierarkey_fields = ("custom_flag",)

    monkeypatch.setattr(
        log_mod, "serialize_setting_value", lambda val, locales: f"{val}:{locales}"
    )

    obj = SimpleNamespace(
        locales=["en"],
        settings=SimpleNamespace(custom_flag="yes"),
        get_instance_data=lambda: {
            "display_settings": {"existing": "dark", "untouched": 123},
            "empty_json": None,
        },
        _meta=SimpleNamespace(
            get_field=lambda path: SimpleNamespace(
                default=lambda: {"missing": "default-val", "from_none": "none-default"}
            )
        ),
    )

    snapshot = log_mod.settings_snapshot(obj, SettingsForm)

    assert snapshot["display_settings.existing"] == "dark"
    assert snapshot["display_settings.missing"] == "default-val"
    assert snapshot["empty_json.from_none"] == "none-default"
    assert snapshot["settings.custom_flag"] == "yes:['en']"
    assert snapshot["display_settings"] == {"untouched": 123}
    assert snapshot["empty_json"] == {}
```
