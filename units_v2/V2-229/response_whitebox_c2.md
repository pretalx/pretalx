# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-229` (`SubmissionsListView.drafts`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/cfp/views/user.py` (dòng 249–259)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_229_SubmissionsListView_drafts.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-229-WB-01 | `START → 1 → 2 → 4 → EXIT` | L257→L259 (thoát vòng lặp) |
| P2 | V2-229-WB-02 | `START → 1 → 2 → 3 → 2 → 4 → EXIT` | L257→L258 (lặp); L257→L259 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-229-WB-01 | P1 | `test_submissions_list_view_drafts_empty_loop` | _stub_submission(monkeypatch, []); view = SubmissionsListView.__new__(SubmissionsListView); view.request = SimpleNamespace(event=object(), user=object()) | assert view.drafts == [] | L257→L259 (thoát vòng lặp) | Pass |
| V2-229-WB-02 | P2 | `test_submissions_list_view_drafts_non_empty_loop` | d1, d2 = (SimpleNamespace(event=None), SimpleNamespace(event=None)); _stub_submission(monkeypatch, [d1, d2]); event = object() (+3 thiết lập) | assert res == [d1, d2]; assert d1.event is event and d2.event is event | L257→L258 (lặp); L257→L259 (thoát vòng lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_229_SubmissionsListView_drafts.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_229_SubmissionsListView_drafts.py
# V2-229 (SubmissionsListView.drafts) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest

from pretalx.cfp.views import user as user_views
from pretalx.cfp.views.user import SubmissionsListView

pytestmark = pytest.mark.unit


def _stub_submission(monkeypatch, items):
    class _QS:
        def with_cfp_page_data(self):
            return items

    monkeypatch.setattr(
        user_views,
        "Submission",
        SimpleNamespace(all_objects=SimpleNamespace(filter=lambda **kw: _QS())),
    )


def test_submissions_list_view_drafts_empty_loop(monkeypatch):
    """Phủ nhánh L257->L259 (thoát vòng lặp ngay khi 0 phần tử)."""
    _stub_submission(monkeypatch, [])
    view = SubmissionsListView.__new__(SubmissionsListView)
    view.request = SimpleNamespace(event=object(), user=object())

    assert view.drafts == []


def test_submissions_list_view_drafts_non_empty_loop(monkeypatch):
    """Phủ nhánh L257->L258 (lặp 2 lần) và L257->L259 (thoát vòng lặp)."""
    d1, d2 = SimpleNamespace(event=None), SimpleNamespace(event=None)
    _stub_submission(monkeypatch, [d1, d2])
    event = object()
    view = SubmissionsListView.__new__(SubmissionsListView)
    view.request = SimpleNamespace(event=event, user=object())

    res = view.drafts
    assert res == [d1, d2]
    assert d1.event is event and d2.event is event
```
