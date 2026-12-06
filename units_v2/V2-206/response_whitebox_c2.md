# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-206` (`SpeakerList.get_queryset`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/agenda/views/speaker.py` (dòng 39–54)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_206_SpeakerList_get_queryset.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-206-WB-01 | `START → 1 → 2 → 3 → EXIT` | L52→L53 (Đúng) |
| P2 | V2-206-WB-02 | `START → 1 → 3 → EXIT` | L52→L54 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-206-WB-01 | P1 | `test_c2_query_present_branch_true` | prefetched_qs, filtered_qs = _patch_orm(monkeypatch); view = SimpleNamespace(request=SimpleNamespace(event=SimpleNamespace(), GET={'q': 'bob'})) | assert SpeakerList.get_queryset(view) is filtered_qs; prefetched_qs.filter.assert_called_once_with(effective_name__icontains='bob') | L52→L53 (Đúng) | Pass |
| V2-206-WB-02 | P2 | `test_c2_query_absent_branch_false` | prefetched_qs, _ = _patch_orm(monkeypatch); view = SimpleNamespace(request=SimpleNamespace(event=SimpleNamespace(), GET={})) | assert SpeakerList.get_queryset(view) is prefetched_qs; prefetched_qs.filter.assert_not_called() | L52→L54 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_206_SpeakerList_get_queryset.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_206_SpeakerList_get_queryset.py
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.agenda.views import speaker as speaker_module
from pretalx.agenda.views.speaker import SpeakerList


def _patch_orm(monkeypatch):
    filtered_qs = MagicMock(name="filtered_qs")
    prefetched_qs = MagicMock(name="prefetched_qs")
    prefetched_qs.filter.return_value = filtered_qs
    ordered_qs = MagicMock(name="ordered_qs")
    ordered_qs.prefetch_related.return_value = prefetched_qs
    base_qs = MagicMock(name="base_qs")
    base_qs.order_by.return_value = ordered_qs

    monkeypatch.setattr(
        speaker_module, "speakers_for_event", MagicMock(return_value=base_qs)
    )
    monkeypatch.setattr(
        speaker_module, "talks_for_event", MagicMock(return_value="TALKS_QS")
    )
    monkeypatch.setattr(speaker_module, "Lower", MagicMock(return_value="LOWER"))
    monkeypatch.setattr(speaker_module, "Prefetch", MagicMock(return_value="PREFETCH"))
    return prefetched_qs, filtered_qs


def test_c2_query_present_branch_true(monkeypatch):
    """Phủ nhánh L52->L53 (Đúng: có tham số q -> gọi filter)."""
    prefetched_qs, filtered_qs = _patch_orm(monkeypatch)
    view = SimpleNamespace(
        request=SimpleNamespace(event=SimpleNamespace(), GET={"q": "bob"})
    )
    assert SpeakerList.get_queryset(view) is filtered_qs
    prefetched_qs.filter.assert_called_once_with(effective_name__icontains="bob")


def test_c2_query_absent_branch_false(monkeypatch):
    """Phủ nhánh L52->L54 (Sai: không có q -> không gọi filter)."""
    prefetched_qs, _ = _patch_orm(monkeypatch)
    view = SimpleNamespace(request=SimpleNamespace(event=SimpleNamespace(), GET={}))
    assert SpeakerList.get_queryset(view) is prefetched_qs
    prefetched_qs.filter.assert_not_called()
```
