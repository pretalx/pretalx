# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-176` (`TrackView.get_generic_title`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 721–729)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_176_TrackView_get_generic_title.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-176-WB-01 | `START → 1 → 3 → 4 → EXIT` | L722→L727 (Sai); L727→L728 (Đúng) |
| P2 | V2-176-WB-02 | `START → 1 → 3 → 5 → EXIT` | L722→L727 (Sai); L727→L729 (Sai) |
| P3 | V2-176-WB-03 | `START → 1 → 2 → EXIT` | L722→L723 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-176-WB-01 | P1 | `test_V2_176_C2_02_instance_none_action_create_branch` | view = SimpleNamespace(action='create'); result = TrackView.get_generic_title(view) | assert str(result) == 'New track' | L722→L727 (Sai); L727→L728 (Đúng) | Pass |
| V2-176-WB-02 | P2 | `test_V2_176_C2_03_instance_none_action_other_branch` | view = SimpleNamespace(action='list'); result = TrackView.get_generic_title(view) | assert str(result) == 'Tracks' | L722→L727 (Sai); L727→L729 (Sai) | Pass |
| V2-176-WB-03 | P3 | `test_V2_176_C2_01_instance_truthy_branch` | view = SimpleNamespace(action='create'); instance = SimpleNamespace(name='AI'); result = TrackView.get_generic_title(view, instance=instance) | assert str(result) == str(phrases.submission.track + f' {phrases.base.quotation_open}AI{phrases.base.quotatio… | L722→L723 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_176_TrackView_get_generic_title.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_176_TrackView_get_generic_title.py
from types import SimpleNamespace

from pretalx.common.text.phrases import phrases
from pretalx.orga.views.cfp import TrackView


def test_V2_176_C2_01_instance_truthy_branch():
    """Phủ nhánh L722→L723 (True)."""
    view = SimpleNamespace(action="create")
    instance = SimpleNamespace(name="AI")

    result = TrackView.get_generic_title(view, instance=instance)

    assert str(result) == str(
        phrases.submission.track
        + f" {phrases.base.quotation_open}AI{phrases.base.quotation_close}"
    )


def test_V2_176_C2_02_instance_none_action_create_branch():
    """Phủ nhánh L722→L727 (False), L727→L728 (True)."""
    view = SimpleNamespace(action="create")

    result = TrackView.get_generic_title(view)

    assert str(result) == "New track"


def test_V2_176_C2_03_instance_none_action_other_branch():
    """Phủ nhánh L722→L727 (False), L727→L729 (False)."""
    view = SimpleNamespace(action="list")

    result = TrackView.get_generic_title(view)

    assert str(result) == "Tracks"
```
