# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-368` (`SpeakerProfile.get_display_name`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/person/models/profile.py` (dòng 167–171)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_368_SpeakerProfile_get_display_name.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-368-WB-01 | `START → 1 → 3 → EXIT` | L169→L171 (Sai) |
| P2 | V2-368-WB-02 | `START → 1 → 2 → EXIT` | L169→L170 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-368-WB-01 | P1 | `test_V2_368_C2_branch_L169_false_returns_unnamed_speaker` | profile = SimpleNamespace(name='', user=None) | assert SpeakerProfile.get_display_name(profile, allow_empty=False) == 'Unnamed speaker' | L169→L171 (Sai) | Pass |
| V2-368-WB-02 | P2 | `test_V2_368_C2_branch_L169_true_with_name_or_allow_empty` | p_name = SimpleNamespace(name='Alice', user=None); p_user = SimpleNamespace(name=None, user=SimpleNamespace(name='Bob')); p_empty = SimpleNamespace(name='', user=None) | assert SpeakerProfile.get_display_name(p_name) == 'Alice'; assert SpeakerProfile.get_display_name(p_user) == 'Bob'; assert SpeakerProfile.get_display_name(p_empty, allow_empty=True) == '' | L169→L170 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_368_SpeakerProfile_get_display_name.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_368_SpeakerProfile_get_display_name.py
from types import SimpleNamespace

from pretalx.person.models.profile import SpeakerProfile


def test_V2_368_C2_branch_L169_true_with_name_or_allow_empty():
    """Phủ nhánh L169→L170 (Đúng): có tên (profile/user) hoặc allow_empty=True."""
    p_name = SimpleNamespace(name="Alice", user=None)
    assert SpeakerProfile.get_display_name(p_name) == "Alice"

    p_user = SimpleNamespace(name=None, user=SimpleNamespace(name="Bob"))
    assert SpeakerProfile.get_display_name(p_user) == "Bob"

    p_empty = SimpleNamespace(name="", user=None)
    assert SpeakerProfile.get_display_name(p_empty, allow_empty=True) == ""


def test_V2_368_C2_branch_L169_false_returns_unnamed_speaker():
    """Phủ nhánh L169→L171 (Sai): không có tên và allow_empty=False."""
    profile = SimpleNamespace(name="", user=None)
    assert SpeakerProfile.get_display_name(profile, allow_empty=False) == "Unnamed speaker"
```
