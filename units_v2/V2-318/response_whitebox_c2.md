# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-318` (`SubmissionValuesMixin.get_filter_options`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 178–183)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_318_SubmissionValuesMixin_get_filter_options.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-318-WB-01 | `START → 1 → 3 → EXIT` | L181→L183 (Sai) |
| P2 | V2-318-WB-02 | `START → 1 → 3 → EXIT` | L181→L183 (Sai) |
| P3 | V2-318-WB-03 | `START → 1 → 3 → EXIT` | L181→L183 (Sai) |
| P4 | V2-318-WB-04 | `START → 1 → 2 → 3 → EXIT` | L181→L182 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-318-WB-01 | P1 | `test_submission_values_mixin_get_filter_options[user1-False-False]` | Tham số (user, only_reviewer, expected_limit) = (None, False, False); event = SimpleNamespace(pk=10); options = _DummyTable.get_filter_options(event, user) | assert options['base'] is True; assert 'can_view_speakers' in options; assert options['limit_tracks'] == ['Track A'] (+1 assert) | L181→L183 (Sai) | Pass |
| V2-318-WB-02 | P2 | `test_submission_values_mixin_get_filter_options[user2-False-False]` | Tham số (user, only_reviewer, expected_limit) = (SimpleNamespace(pk=None), False, False); event = SimpleNamespace(pk=10); options = _DummyTable.get_filter_options(event, user) | assert options['base'] is True; assert 'can_view_speakers' in options; assert options['limit_tracks'] == ['Track A'] (+1 assert) | L181→L183 (Sai) | Pass |
| V2-318-WB-03 | P3 | `test_submission_values_mixin_get_filter_options[None-False-False]` | Tham số (user, only_reviewer, expected_limit) = (SimpleNamespace(pk=1, has_perm=lambda perm, ev: True), False, False); event = SimpleNamespace(pk=10); options = _DummyTable.get_filter_options(event, user) | assert options['base'] is True; assert 'can_view_speakers' in options; assert options['limit_tracks'] == ['Track A'] (+1 assert) | L181→L183 (Sai) | Pass |
| V2-318-WB-04 | P4 | `test_submission_values_mixin_get_filter_options[user3-True-True]` | Tham số (user, only_reviewer, expected_limit) = (SimpleNamespace(pk=2, has_perm=lambda perm, ev: False, get_reviewer_tracks=lambda ev: ['Track A']), True, True); event = SimpleNamespace(pk=10); options = _DummyTable.get… | assert options['base'] is True; assert 'can_view_speakers' in options; assert options['limit_tracks'] == ['Track A'] (+1 assert) | L181→L182 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_318_SubmissionValuesMixin_get_filter_options.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_318_SubmissionValuesMixin_get_filter_options.py
# U246 (SubmissionValuesMixin.get_filter_options) — Bộ test Hộp trắng (C2)
from decimal import Decimal
from types import SimpleNamespace
import pytest
from pretalx.orga.tables import submission as submission_tables
from pretalx.orga.tables.submission import ReviewTable, SubmissionValuesMixin


pytestmark = pytest.mark.unit

def _patch_review_table_init(monkeypatch):
    def fake_super_init(self, *args, **kwargs):
        self.exclude = list(kwargs.get("exclude", []))
        self.for_export = kwargs.get("for_export", False)
        self.filterset = kwargs.get("filterset", None)
        self.extra_columns = kwargs.get("extra_columns", [])

    monkeypatch.setattr(SubmissionValuesMixin, "__init__", fake_super_init)
    monkeypatch.setattr(
        submission_tables, "render_to_string", lambda template, ctx: "<th>Actions</th>"
    )


@pytest.mark.parametrize(
    ("user", "only_reviewer", "expected_limit"),
    (
        (None, False, False),
        (SimpleNamespace(pk=None), False, False),
        (SimpleNamespace(pk=1, has_perm=lambda perm, ev: True), False, False),
        (
            SimpleNamespace(
                pk=2,
                has_perm=lambda perm, ev: False,
                get_reviewer_tracks=lambda ev: ["Track A"],
            ),
            True,
            True,
        ),
    ),
)
def test_submission_values_mixin_get_filter_options(
    monkeypatch, user, only_reviewer, expected_limit
):
    class _BaseTable:
        @classmethod
        def get_filter_options(cls, event, usr):
            return {"base": True}

    class _DummyTable(SubmissionValuesMixin, _BaseTable):
        pass

    monkeypatch.setattr(
        submission_tables, "is_only_reviewer", lambda usr, ev: only_reviewer
    )
    event = SimpleNamespace(pk=10)

    options = _DummyTable.get_filter_options(event, user)

    assert options["base"] is True
    assert "can_view_speakers" in options
    if expected_limit:
        assert options["limit_tracks"] == ["Track A"]
    else:
        assert "limit_tracks" not in options
```
