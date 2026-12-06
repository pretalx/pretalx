# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-010` (`LogMixin.log_action`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/models/mixins.py` (dòng 71–120)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_010_LogMixin_log_action.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 23`, `E = 33`, `V(G) = 12`, `C2 = 20/20 (100.0%)`)
- Số ca kiểm thử thực tế: **10 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-010-WB-01 | `START → 1 → 2 → EXIT` | L81→L82 (Đúng) |
| P2 | V2-010-WB-02 | `START → 1 → 2 → EXIT` | L81→L82 (Đúng) |
| P3 | V2-010-WB-03 | `START → 1 → 3 → 7 → 14 → 21 → EXIT` | L81→L84 (Sai); L84→L90 (Sai); L103→L113 (Sai) |
| P4 | V2-010-WB-04 | `START → 1 → 2 → EXIT` | L81→L82 (Đúng) |
| P5 | V2-010-WB-05 | `START → 1 → 3 → 4 → 6 → EXIT` | L81→L84 (Sai); L84→L85 (Đúng); L85→L88 (Sai) |
| P6 | V2-010-WB-06 | `START → 1 → 3 → 4 → 5 → 7 → 8 → 9 → EXIT` | L81→L84 (Sai); L84→L85 (Đúng); L85→L86 (Đúng); L96→L97 (Đúng) |
| P7 | V2-010-WB-07 | `START → 1 → 3 → 7 → 14 → 15 → 16 → EXIT` | L81→L84 (Sai); L84→L90 (Sai); L103→L104 (Đúng); L104→L105 (Đúng) |
| P8 | V2-010-WB-08 | `START → 1 → 3 → 4 → 5 → 7 → 8 → 10 → 11 → 12 → 13 → 14 → 15 → 17 → 18 → 17 → 20 → 21 → EXIT` | L81→L84 (Sai); L84→L85 (Đúng); L85→L86 (Đúng); L96→L98 (Sai); L98→L99 (Đúng); L99→L100 (Đúng); L103→L104 (Đúng); L104→L108 (Sai); L108→L109 (lặp); L108→L111 (thoát vòng lặp); L109→L108 (Sai) |
| P9 | V2-010-WB-09 | `START → 1 → 3 → 7 → 8 → 10 → 11 → 13 → 14 → 15 → 17 → 18 → 17 → 20 → 21 → EXIT ; START → 1 → 3 → 7 → 8 → 10 → 11 → 13 → 14 → 15 → 17 → 18 → 19 → 17 → 20 → 21 → EXIT` | L81→L84 (Sai); L84→L90 (Sai); L96→L98 (Sai); L98→L99 (Đúng); L99→L101 (Sai); L103→L104 (Đúng); L104→L108 (Sai); L108→L109 (lặp); L108→L111 (thoát vòng lặp); L109→L108 (Sai); L109→L110 (Đúng) |
| P10 | V2-010-WB-10 | `START → 1 → 3 → 7 → 8 → 10 → 14 → 15 → 17 → 18 → 17 → 20 → 21 → EXIT` | L81→L84 (Sai); L84→L90 (Sai); L96→L98 (Sai); L98→L103 (Sai); L103→L104 (Đúng); L104→L108 (Sai); L108→L109 (lặp); L108→L111 (thoát vòng lặp); L109→L108 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-010-WB-01 | P1 | `test_log_action_returns_early_when_unsaved_or_non_int_pk[True-1]` | Tham số (adding, pk) = (True, 1); created = []; obj = _DummyLogModel(pk=pk, adding=adding) | assert obj.log_action('dummy.create') is None; assert created == [] | L81→L82 (Đúng) | Pass |
| V2-010-WB-02 | P2 | `test_log_action_returns_early_when_unsaved_or_non_int_pk[False-None]` | Tham số (adding, pk) = (False, None); created = []; obj = _DummyLogModel(pk=pk, adding=adding) | assert obj.log_action('dummy.create') is None; assert created == [] | L81→L82 (Đúng) | Pass |
| V2-010-WB-03 | P3 | `test_log_action_without_data_or_diff_creates_log_with_none_data` | created = []; obj = _DummyLogModel(); result = obj.log_action('custom.action') | assert result == 'log-entry'; assert created[0]['data'] is None | L81→L84 (Sai); L84→L90 (Sai); L103→L113 (Sai) | Pass |
| V2-010-WB-04 | P4 | `test_log_action_returns_early_when_unsaved_or_non_int_pk[False-abc]` | Tham số (adding, pk) = (False, 'abc'); created = []; obj = _DummyLogModel(pk=pk, adding=adding) | assert obj.log_action('dummy.create') is None; assert created == [] | L81→L82 (Đúng) | Pass |
| V2-010-WB-05 | P5 | `test_log_action_returns_early_for_relative_action_without_prefix` | created = []; obj = _DummyLogModel(log_prefix=None) | assert obj.log_action('.create') is None; assert created == [] | L81→L84 (Sai); L84→L85 (Đúng); L85→L88 (Sai) | Pass |
| V2-010-WB-06 | P6 | `test_log_action_returns_early_when_diff_has_no_changes_and_no_data` | created = []; obj = _DummyLogModel() | assert obj.log_action('.update', old_data={'a': 1}, new_data={'a': 1}) is None; assert created == [] | L81→L84 (Sai); L84→L85 (Đúng); L85→L86 (Đúng); L96→L97 (Đúng) | Pass |
| V2-010-WB-07 | P7 | `test_log_action_raises_type_error_for_non_dict_data` | obj = _DummyLogModel(); obj.log_action('custom.action', data=['not-a-dict']) | Ném ngoại lệ (pytest.raises(TypeError, match='dictionary')) | L81→L84 (Sai); L84→L90 (Sai); L103→L104 (Đúng); L104→L105 (Đúng) | Pass |
| V2-010-WB-08 | P8 | `test_log_action_creates_log_with_changes_when_data_is_none` | created = []; obj = _DummyLogModel(); result = obj.log_action('.update', person='alice', orga=True, old_data={'title': 'old', '… | assert result == 'log-entry'; assert len(created) == 1; assert created[0]['action_type'] == 'dummy.item.update' (+3 assert) | L81→L84 (Sai); L84→L85 (Đúng); L85→L86 (Đúng); L96→L98 (Sai); L98→L99 (Đúng); L99→L100 (Đúng); L103→L104 (Đúng); L104→L108 (Sai); L108→L109 (lặp); L108→L111 (thoát vòng lặp); L109→L108 (Sai) | Pass |
| V2-010-WB-09 | P9 | `test_log_action_merges_changes_into_existing_data_and_masks_sensitive_keys` | created = []; obj = _DummyLogModel(); content = SimpleNamespace(pk=99) (+1 thiết lập) | assert created[0]['action_type'] == 'custom.action'; assert created[0]['content_object'] is content; assert created[0]['data'] == {'password': '********', 'empty_secret': '', 'note': 'ok', 'changes': {'title': … | L81→L84 (Sai); L84→L90 (Sai); L96→L98 (Sai); L98→L99 (Đúng); L99→L101 (Sai); L103→L104 (Đúng); L104→L108 (Sai); L108→L109 (lặp); L108→L111 (thoát vòng lặp); L109→L108 (Sai); L109→L110 (Đúng) | Pass |
| V2-010-WB-10 | P10 | `test_log_action_with_empty_changes_and_truthy_data_skips_changes_key` | created = []; obj = _DummyLogModel(); obj.log_action('custom.action', data={'note': 'kept'}, old_data={'a': 1}) | assert created[0]['data'] == {'note': 'kept'} | L81→L84 (Sai); L84→L90 (Sai); L96→L98 (Sai); L98→L103 (Sai); L103→L104 (Đúng); L104→L108 (Sai); L108→L109 (lặp); L108→L111 (thoát vòng lặp); L109→L108 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_010_LogMixin_log_action.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_010_LogMixin_log_action.py
# U032 (LogMixin.log_action) — Bộ test Hộp trắng (C2)
import uuid
from types import SimpleNamespace
import pytest
from django.db import models
from pretalx.common.models.mixins import LogMixin, drop_sensitive_keys


pytestmark = pytest.mark.unit

class _BaseDeleteModel:
    def __init__(self):
        self.delete_calls = []

    def delete(self, *args, **kwargs):
        self.delete_calls.append((args, kwargs))
        return "deleted"

class _DummyLogModel(LogMixin, _BaseDeleteModel):
    log_prefix = "dummy.item"

    def __init__(self, pk=1, adding=False, log_prefix="dummy.item", log_parent=None):
        super().__init__()
        self.pk = pk
        self._state = SimpleNamespace(adding=adding)
        self.log_prefix = log_prefix
        self.log_parent = log_parent
        self.event = SimpleNamespace(slug="conf")

    def _log_event_kwargs(self):
        return {"event": self.event}


@pytest.mark.parametrize(
    ("adding", "pk"),
    (
        (True, 1),
        (False, None),
        (False, "abc"),
    ),
)
def test_log_action_returns_early_when_unsaved_or_non_int_pk(monkeypatch, adding, pk):
    created = []
    monkeypatch.setattr(
        "pretalx.common.models.mixins.ActivityLog.objects.create",
        lambda **kwargs: created.append(kwargs),
    )
    obj = _DummyLogModel(pk=pk, adding=adding)

    assert obj.log_action("dummy.create") is None
    assert created == []


def test_log_action_returns_early_for_relative_action_without_prefix(monkeypatch):
    created = []
    monkeypatch.setattr(
        "pretalx.common.models.mixins.ActivityLog.objects.create",
        lambda **kwargs: created.append(kwargs),
    )
    obj = _DummyLogModel(log_prefix=None)

    assert obj.log_action(".create") is None
    assert created == []


def test_log_action_returns_early_when_diff_has_no_changes_and_no_data(monkeypatch):
    created = []
    monkeypatch.setattr(
        "pretalx.common.models.mixins.ActivityLog.objects.create",
        lambda **kwargs: created.append(kwargs),
    )
    monkeypatch.setattr(
        "pretalx.common.log.compute_log_changes", lambda old, new: {}
    )
    obj = _DummyLogModel()

    assert obj.log_action(".update", old_data={"a": 1}, new_data={"a": 1}) is None
    assert created == []


def test_log_action_creates_log_with_changes_when_data_is_none(monkeypatch):
    created = []
    monkeypatch.setattr(
        "pretalx.common.models.mixins.ActivityLog.objects.create",
        lambda **kwargs: created.append(kwargs) or "log-entry",
    )
    monkeypatch.setattr(
        "pretalx.common.log.compute_log_changes",
        lambda old, new: {"title": ["old", "new"]},
    )
    obj = _DummyLogModel()

    result = obj.log_action(
        ".update",
        person="alice",
        orga=True,
        old_data={"title": "old", "password": "a"},
        new_data={"title": "new", "password": "b"},
    )

    assert result == "log-entry"
    assert len(created) == 1
    assert created[0]["action_type"] == "dummy.item.update"
    assert created[0]["content_object"] is obj
    assert created[0]["data"] == {"changes": {"title": ["old", "new"]}}
    assert created[0]["is_orga_action"] is True


def test_log_action_merges_changes_into_existing_data_and_masks_sensitive_keys(
    monkeypatch,
):
    created = []
    monkeypatch.setattr(
        "pretalx.common.models.mixins.ActivityLog.objects.create",
        lambda **kwargs: created.append(kwargs) or "log-entry",
    )
    monkeypatch.setattr(
        "pretalx.common.log.compute_log_changes",
        lambda old, new: {"title": ["a", "b"]},
    )
    obj = _DummyLogModel()
    content = SimpleNamespace(pk=99)

    obj.log_action(
        "custom.action",
        data={"password": "raw", "empty_secret": "", "note": "ok"},
        content_object=content,
        old_data={"title": "a"},
        new_data={"title": "b"},
    )

    assert created[0]["action_type"] == "custom.action"
    assert created[0]["content_object"] is content
    assert created[0]["data"] == {
        "password": "********",
        "empty_secret": "",
        "note": "ok",
        "changes": {"title": ["a", "b"]},
    }


def test_log_action_with_empty_changes_and_truthy_data_skips_changes_key(monkeypatch):
    created = []
    monkeypatch.setattr(
        "pretalx.common.models.mixins.ActivityLog.objects.create",
        lambda **kwargs: created.append(kwargs) or "log-entry",
    )
    monkeypatch.setattr("pretalx.common.log.compute_log_changes", lambda old, new: {})
    obj = _DummyLogModel()

    obj.log_action("custom.action", data={"note": "kept"}, old_data={"a": 1})

    assert created[0]["data"] == {"note": "kept"}


def test_log_action_without_data_or_diff_creates_log_with_none_data(monkeypatch):
    created = []
    monkeypatch.setattr(
        "pretalx.common.models.mixins.ActivityLog.objects.create",
        lambda **kwargs: created.append(kwargs) or "log-entry",
    )
    obj = _DummyLogModel()

    result = obj.log_action("custom.action")

    assert result == "log-entry"
    assert created[0]["data"] is None


def test_log_action_raises_type_error_for_non_dict_data():
    obj = _DummyLogModel()

    with pytest.raises(TypeError, match="dictionary"):
        obj.log_action("custom.action", data=["not-a-dict"])
```
