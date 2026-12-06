# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-211` (`DocumentedI18nField.to_representation`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/api/serializers/mixins.py` (dòng 32–36)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_211_DocumentedI18nField_to_representation.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-211-WB-01 | `START → 1 → 2 → EXIT` | L34→L35 (Đúng) |
| P2 | V2-211-WB-02 | `START → 1 → 3 → EXIT` | L34→L36 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-211-WB-01 | P1 | `test_V2_211_C2_branch_L34_true_override_locale_returns_str` | super_mock = MagicMock(return_value={'en': 'Hello'}); field = DocumentedI18nField(); field.parent = SimpleNamespace(context={'override_locale': 'en'}) (+1 thiết lập) | assert result == '12345'; super_mock.assert_not_called() | L34→L35 (Đúng) | Pass |
| V2-211-WB-02 | P2 | `test_V2_211_C2_branch_L34_false_no_override_calls_super` | super_mock = MagicMock(return_value={'en': 'Hello'}); field = DocumentedI18nField(); field.parent = SimpleNamespace(context={'override_locale': ''}) (+2 thiết lập) | assert result == {'en': 'Hello'}; super_mock.assert_called_once_with(value) | L34→L36 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_211_DocumentedI18nField_to_representation.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_211_DocumentedI18nField_to_representation.py
# V2-211 (DocumentedI18nField.to_representation) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from i18nfield.rest_framework import I18nField

from pretalx.api.serializers.mixins import DocumentedI18nField

pytestmark = pytest.mark.unit


def test_V2_211_C2_branch_L34_true_override_locale_returns_str(monkeypatch):
    super_mock = MagicMock(return_value={"en": "Hello"})
    monkeypatch.setattr(I18nField, "to_representation", super_mock)

    field = DocumentedI18nField()
    field.parent = SimpleNamespace(context={"override_locale": "en"})

    result = field.to_representation(12345)

    assert result == "12345"
    super_mock.assert_not_called()


def test_V2_211_C2_branch_L34_false_no_override_calls_super(monkeypatch):
    super_mock = MagicMock(return_value={"en": "Hello"})
    monkeypatch.setattr(I18nField, "to_representation", super_mock)

    field = DocumentedI18nField()
    field.parent = SimpleNamespace(context={"override_locale": ""})
    value = {"en": "Hello"}

    result = field.to_representation(value)

    assert result == {"en": "Hello"}
    super_mock.assert_called_once_with(value)
```
