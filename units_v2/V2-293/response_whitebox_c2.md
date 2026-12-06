# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-293` (`BaseEventExtraLinkFormSet.save_new`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/event/interfaces/forms/event.py` (dòng 429–434)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_293_BaseEventExtraLinkFormSet_save_new.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-293-WB-01 | `START → 1 → 2 → 3 → EXIT ; START → 1 → 3 → EXIT` | L432→L433 (Đúng); L432→L434 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-293-WB-01 | P1 | `test_base_event_extra_link_formset_save_new_sets_role_and_respects_commit` | saved_instances = []; formset = event_forms.BaseEventExtraLinkFormSet.__new__(event_forms.BaseEventExtraLinkFor…; formset.role = 'footer' (+2 thiết lập) | assert inst_committed.role == 'footer'; assert inst_uncommitted.role == 'footer'; assert saved_instances == [inst_committed] | L432→L433 (Đúng); L432→L434 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_293_BaseEventExtraLinkFormSet_save_new.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_293_BaseEventExtraLinkFormSet_save_new.py
# U350 (BaseEventExtraLinkFormSet.save_new) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django import forms
from django.forms.models import BaseInlineFormSet
from pretalx.event.interfaces.forms import event as event_forms
from pretalx.event.models.event import Event


pytestmark = pytest.mark.unit

class _DummyRelQuery:
    def __init__(self, pks=()):
        self._pks = list(pks)

    def all(self):
        return self

    def filter(self, **kwargs):
        return self

    def values_list(self, *args, **kwargs):
        return list(self._pks)

def _make_event_instance(
    *,
    show_featured="always",
    custom_domain="",
    use_tracks=True,
    plugin_locales=(),
    submission_type_pks=(1,),
    track_pks=(2,),
):
    ev = Event(
        slug="conf",
        name="Conf",
        locales="en",
        content_locales="en",
        custom_domain=custom_domain,
        feature_flags={
            "show_featured": show_featured,
            "use_tracks": use_tracks,
        },
    )
    ev.urls = SimpleNamespace(featured="/conf/featured/")
    ev.plugin_locales = list(plugin_locales)
    ev.available_content_locales = [("en", "English")]
    ev._sub_types_qs = _DummyRelQuery(submission_type_pks)
    ev._tracks_qs = _DummyRelQuery(track_pks)
    return ev


def test_base_event_extra_link_formset_save_new_sets_role_and_respects_commit(monkeypatch):
    saved_instances = []

    def fake_save_new(self, form, commit=True):
        inst = SimpleNamespace(
            role=None,
            save=lambda: saved_instances.append(inst),
        )
        return inst

    monkeypatch.setattr(BaseInlineFormSet, "save_new", fake_save_new)

    formset = event_forms.BaseEventExtraLinkFormSet.__new__(
        event_forms.BaseEventExtraLinkFormSet
    )
    formset.role = "footer"

    inst_committed = formset.save_new(form=SimpleNamespace(), commit=True)
    inst_uncommitted = formset.save_new(form=SimpleNamespace(), commit=False)

    assert inst_committed.role == "footer"
    assert inst_uncommitted.role == "footer"
    assert saved_instances == [inst_committed]
```
