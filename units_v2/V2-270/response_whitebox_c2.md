# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-270` (`I18nStrJSONEncoder.default`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/text/serialize.py` (dòng 33–36)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_270_I18nStrJSONEncoder_default.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-270-WB-01 | `START → 1 → 2 → EXIT` | L34→L35 (Đúng) |
| P2 | V2-270-WB-02 | `START → 1 → 3 → EXIT` | L34→L36 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-270-WB-01 | P1 | `test_c2_branch_L34_L35_lazy_i18n_string` | encoder = I18nStrJSONEncoder(); result = encoder.default(LazyI18nString({'en': 'Talk title'})) | assert result == 'Talk title' | L34→L35 (Đúng) | Pass |
| V2-270-WB-02 | P2 | `test_c2_branch_L34_L36_fallback_to_super` | called_with = []; encoder = I18nStrJSONEncoder(); sentinel = object() (+1 thiết lập) | assert result == 'fallback'; assert called_with == [sentinel] | L34→L36 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_270_I18nStrJSONEncoder_default.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_270_I18nStrJSONEncoder_default.py
# V2-270 (I18nStrJSONEncoder.default) — Bộ test Hộp trắng (C2)
import pytest
from django.utils import translation
from i18nfield.strings import LazyI18nString
from i18nfield.utils import I18nJSONEncoder

from pretalx.common.text.serialize import I18nStrJSONEncoder

pytestmark = pytest.mark.unit


def test_c2_branch_L34_L35_lazy_i18n_string():
    encoder = I18nStrJSONEncoder()
    with translation.override("en"):
        result = encoder.default(LazyI18nString({"en": "Talk title"}))
    assert result == "Talk title"


def test_c2_branch_L34_L36_fallback_to_super(monkeypatch):
    called_with = []

    def stub_super_default(self, obj):
        called_with.append(obj)
        return "fallback"

    monkeypatch.setattr(I18nJSONEncoder, "default", stub_super_default)
    encoder = I18nStrJSONEncoder()
    sentinel = object()
    result = encoder.default(sentinel)
    assert result == "fallback"
    assert called_with == [sentinel]
```
