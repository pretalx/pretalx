# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-064` (`SubmissionTable.__init__`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 349–366)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_064_SubmissionTable___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 16`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-064-WB-01 | `START → 1 → 3 → 5 → 7 → 9 → EXIT` | L352→L356 (Sai); L359→L361 (Sai); L361→L363 (Sai); L363→L365 (Sai); L365→thoát hàm (Sai) |
| P2 | V2-064-WB-02 | `START → 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → EXIT` | L352→L353 (Đúng); L359→L360 (Đúng); L361→L362 (Đúng); L363→L364 (Đúng); L365→L366 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-064-WB-01 | P1 | `test_c2_all_false_branches` | event = SimpleNamespace(get_feature_flag=lambda name: True); table = _make_table(monkeypatch, can_view_speakers=True, has_update_permission=True, even… | assert table.can_view_speakers is True; assert table.exclude == [] | L352→L356 (Sai); L359→L361 (Sai); L361→L363 (Sai); L363→L365 (Sai); L365→thoát hàm (Sai) | Pass |
| V2-064-WB-02 | P2 | `test_c2_all_true_branches` | table = _make_table(monkeypatch, can_view_speakers=None, has_speaker_perm=False, has_upda… | assert table.can_view_speakers is False; assert table.exclude == ['speakers', 'speaker_ids', 'is_featured', 'actions', 'internal_notes', 'speaker_emai… | L352→L353 (Đúng); L359→L360 (Đúng); L361→L362 (Đúng); L363→L364 (Đúng); L365→L366 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_064_SubmissionTable___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_064_SubmissionTable___init.py
# V2-064 (SubmissionTable.__init__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.orga.tables.submission import SubmissionTable

pytestmark = pytest.mark.unit


def _make_table(
    monkeypatch,
    *,
    can_view_speakers=None,
    has_speaker_perm=True,
    has_update_permission=True,
    event=None,
):
    def fake_super_init(self, *args, **kwargs):
        self.exclude = ()
        self.has_update_permission = has_update_permission
        self.event = event
        self.has_event_permission = lambda perm: has_speaker_perm

    monkeypatch.setattr(
        SubmissionTable.__bases__[0], "__init__", fake_super_init, raising=False
    )
    return SubmissionTable(can_view_speakers=can_view_speakers)


def test_c2_all_false_branches(monkeypatch):
    # L352->L356 (F), L359->L361 (F), L361->L363 (F), L363->L365 (F), L365->exit (F)
    event = SimpleNamespace(get_feature_flag=lambda name: True)
    table = _make_table(
        monkeypatch,
        can_view_speakers=True,
        has_update_permission=True,
        event=event,
    )
    assert table.can_view_speakers is True
    assert table.exclude == []


def test_c2_all_true_branches(monkeypatch):
    # L352->L353 (T), L359->L360 (T), L361->L362 (T), L363->L364 (T), L365->L366 (T)
    table = _make_table(
        monkeypatch,
        can_view_speakers=None,
        has_speaker_perm=False,
        has_update_permission=False,
        event=None,
    )
    assert table.can_view_speakers is False
    assert table.exclude == [
        "speakers",
        "speaker_ids",
        "is_featured",
        "actions",
        "internal_notes",
        "speaker_emails",
        "requires_signup",
        "attendee_signup_count",
    ]
```
