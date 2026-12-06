# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-319` (`ReviewTable.submissions_reviewed`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 753–758)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_319_ReviewTable_submissions_reviewed.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-319-WB-01 | `START → 1 → 2 → EXIT` | L754→L755 (Đúng) |
| P2 | V2-319-WB-02 | `START → 1 → 3 → EXIT` | L754→L756 (Sai) |
| P3 | V2-319-WB-03 | `START → 1 → 2 → EXIT` | L754→L755 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-319-WB-01 | P1 | `test_v2_319_c2_branch_true_user_without_pk` | objects_mock = MagicMock(); objects_mock.none.return_value = []; table = ReviewTable.__new__(ReviewTable) (+2 thiết lập) | assert table.submissions_reviewed == []; objects_mock.none.assert_called_once_with(); objects_mock.filter.assert_not_called() | L754→L755 (Đúng) | Pass |
| V2-319-WB-02 | P2 | `test_v2_319_c2_branch_false_authenticated_user` | filtered_qs = MagicMock(); filtered_qs.values_list.return_value = [7, 8]; objects_mock = MagicMock() (+6 thiết lập) | assert table.submissions_reviewed == [7, 8]; objects_mock.filter.assert_called_once_with(user=user, submission__event=event); filtered_qs.values_list.assert_called_once_with('submission_id', flat=True) | L754→L756 (Sai) | Pass |
| V2-319-WB-03 | P3 | `test_v2_319_c2_branch_true_no_user` | objects_mock = MagicMock(); objects_mock.none.return_value = []; table = ReviewTable.__new__(ReviewTable) (+2 thiết lập) | assert table.submissions_reviewed == []; objects_mock.none.assert_called_once_with(); objects_mock.filter.assert_not_called() | L754→L755 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_319_ReviewTable_submissions_reviewed.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_319_ReviewTable_submissions_reviewed.py
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.orga.tables import submission as submission_module
from pretalx.orga.tables.submission import ReviewTable


def test_v2_319_c2_branch_true_no_user(monkeypatch):
    """Phủ nhánh L754->L755 (True): self.request_user là None."""
    objects_mock = MagicMock()
    objects_mock.none.return_value = []
    monkeypatch.setattr(submission_module, "Review", SimpleNamespace(objects=objects_mock))

    table = ReviewTable.__new__(ReviewTable)
    table.request_user = None
    table.event = SimpleNamespace()

    assert table.submissions_reviewed == []
    objects_mock.none.assert_called_once_with()
    objects_mock.filter.assert_not_called()


def test_v2_319_c2_branch_true_user_without_pk(monkeypatch):
    """Phủ nhánh L754->L755 (True): self.request_user có pk falsy."""
    objects_mock = MagicMock()
    objects_mock.none.return_value = []
    monkeypatch.setattr(submission_module, "Review", SimpleNamespace(objects=objects_mock))

    table = ReviewTable.__new__(ReviewTable)
    table.request_user = SimpleNamespace(pk=None)
    table.event = SimpleNamespace()

    assert table.submissions_reviewed == []
    objects_mock.none.assert_called_once_with()
    objects_mock.filter.assert_not_called()


def test_v2_319_c2_branch_false_authenticated_user(monkeypatch):
    """Phủ nhánh L754->L756 (False): self.request_user và pk đều truthy."""
    filtered_qs = MagicMock()
    filtered_qs.values_list.return_value = [7, 8]
    objects_mock = MagicMock()
    objects_mock.filter.return_value = filtered_qs
    monkeypatch.setattr(submission_module, "Review", SimpleNamespace(objects=objects_mock))

    user = SimpleNamespace(pk=5)
    event = SimpleNamespace(slug="ev")
    table = ReviewTable.__new__(ReviewTable)
    table.request_user = user
    table.event = event

    assert table.submissions_reviewed == [7, 8]
    objects_mock.filter.assert_called_once_with(user=user, submission__event=event)
    filtered_qs.values_list.assert_called_once_with("submission_id", flat=True)
```
