# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-312` (`TrackTable.__init__`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/tables/cfp.py` (dòng 181–185)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_312_TrackTable___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-312-WB-01 | `START → 1 → EXIT` | L184→thoát hàm (Sai) |
| P2 | V2-312-WB-02 | `START → 1 → 2 → EXIT` | L184→L185 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-312-WB-01 | P1 | `test_track_table_init_attendee_signup_exclude[True-expected_excluded0]` | Tham số (attendee_signup, expected_excluded) = (True, []); event = SimpleNamespace(get_feature_flag=lambda flag: attendee_signup); table = TrackTable(event=event) | assert table.exclude == expected_excluded | L184→thoát hàm (Sai) | Pass |
| V2-312-WB-02 | P2 | `test_track_table_init_attendee_signup_exclude[False-expected_excluded1]` | Tham số (attendee_signup, expected_excluded) = (False, ['attendee_signup_required']); event = SimpleNamespace(get_feature_flag=lambda flag: attendee_signup); table = TrackTable(event=event) | assert table.exclude == expected_excluded | L184→L185 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_312_TrackTable___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_312_TrackTable___init.py
# U363 (TrackTable.__init__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.tables import DragsortTable
from pretalx.orga.tables.cfp import SubmitterAccessCodeTable, TrackTable


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("attendee_signup", "expected_excluded"),
    (
        (True, []),
        (False, ["attendee_signup_required"]),
    ),
)
def test_track_table_init_attendee_signup_exclude(
    monkeypatch, attendee_signup, expected_excluded
):
    def fake_super_init(self, *args, **kwargs):
        self.event = kwargs["event"]
        self.exclude = ()

    monkeypatch.setattr(DragsortTable, "__init__", fake_super_init)
    event = SimpleNamespace(get_feature_flag=lambda flag: attendee_signup)

    table = TrackTable(event=event)

    assert table.exclude == expected_excluded
```
