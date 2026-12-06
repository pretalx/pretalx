# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-316` (`SpeakerTable.get_visible_submissions`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/tables/speaker.py` (dòng 323–335)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_316_SpeakerTable_get_visible_submissions.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-316-WB-01 | `START → 1 → 2 → 3 → EXIT` | L324→L325 (Đúng) |
| P2 | V2-316-WB-02 | `START → 1 → 3 → EXIT` | L324→L335 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-316-WB-01 | P1 | `test_v2_316_c2_branch_true_prefetches_when_missing_attr` | ordered_qs = MagicMock(); qs = MagicMock(); qs.order_by.return_value = ordered_qs (+4 thiết lập) | assert SpeakerTable.get_visible_submissions(table, rec1) == ['sub_a']; assert rec2.visible_submissions == ['sub_a'] | L324→L325 (Đúng) | Pass |
| V2-316-WB-02 | P2 | `test_v2_316_c2_branch_false_returns_cached_attr` | prefetch_mock = MagicMock(); rec = SimpleNamespace(visible_submissions=['cached_sub']); table = SimpleNamespace(event=SimpleNamespace(), user=SimpleNamespace(), paginated_rows=[… | assert SpeakerTable.get_visible_submissions(table, rec) == ['cached_sub']; prefetch_mock.assert_not_called() | L324→L335 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_316_SpeakerTable_get_visible_submissions.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_316_SpeakerTable_get_visible_submissions.py
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.orga.tables import speaker as speaker_module
from pretalx.orga.tables.speaker import SpeakerTable


def test_v2_316_c2_branch_true_prefetches_when_missing_attr(monkeypatch):
    """Phủ nhánh L324->L325 (True): record chưa có visible_submissions."""
    ordered_qs = MagicMock()
    qs = MagicMock()
    qs.order_by.return_value = ordered_qs
    monkeypatch.setattr(speaker_module, "submissions_for_user", MagicMock(return_value=qs))
    sentinel_prefetch = object()
    monkeypatch.setattr(speaker_module, "Prefetch", MagicMock(return_value=sentinel_prefetch))

    def fake_prefetch(objects, prefetch):
        assert prefetch is sentinel_prefetch
        for obj in objects:
            obj.visible_submissions = ["sub_a"]

    monkeypatch.setattr(speaker_module, "prefetch_related_objects", fake_prefetch)

    rec1 = SimpleNamespace()
    rec2 = SimpleNamespace()
    table = SimpleNamespace(
        event=SimpleNamespace(),
        user=SimpleNamespace(),
        paginated_rows=[SimpleNamespace(record=rec1), SimpleNamespace(record=rec2)],
    )

    assert SpeakerTable.get_visible_submissions(table, rec1) == ["sub_a"]
    assert rec2.visible_submissions == ["sub_a"]


def test_v2_316_c2_branch_false_returns_cached_attr(monkeypatch):
    """Phủ nhánh L324->L335 (False): record đã có visible_submissions."""
    prefetch_mock = MagicMock()
    monkeypatch.setattr(speaker_module, "prefetch_related_objects", prefetch_mock)

    rec = SimpleNamespace(visible_submissions=["cached_sub"])
    table = SimpleNamespace(event=SimpleNamespace(), user=SimpleNamespace(), paginated_rows=[])

    assert SpeakerTable.get_visible_submissions(table, rec) == ["cached_sub"]
    prefetch_mock.assert_not_called()
```
