# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-039` (`SpeakerMergeForm.__init__`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/person/interfaces/forms/profile.py` (dòng 250–316)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_039_SpeakerMergeForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 21`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-039-WB-01 | `START → 1 → 2 → 3 → 4 → 5 → 2 → 6 → 7 → 8 → 9 → 10 → 11 → 12 → 13 → 11 → EXIT ; START → 1 → 2 → 3 → 5 → 2 → 6 → 7 → 8 → 9 → 10 → 11 → 12 → 14 → 11 → EXIT` | L257→L258 (lặp); L257→L274 (thoát vòng lặp); L260→L261 (Đúng); L260→L263 (Sai); L274→L275 (Đúng); L284→L285 (Đúng); L305→L306 (lặp); L305→thoát hàm (thoát vòng lặp); L308→L309 (Đúng); L308→L310 (Sai) |
| P2 | V2-039-WB-02 | `START → 1 → 2 → 3 → 4 → 5 → 2 → 6 → 8 → 10 → 11 → EXIT ; START → 1 → 2 → 3 → 5 → 2 → 6 → 8 → 10 → 11 → EXIT` | L257→L258 (lặp); L257→L274 (thoát vòng lặp); L260→L261 (Đúng); L260→L263 (Sai); L274→L282 (Sai); L284→L292 (Sai); L305→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-039-WB-01 | P1 | `test_speaker_merge_form_init_populates_diff_items` | event = _make_event(locales=('en', 'de'), named_locales=(('en', 'English'), ('de', 'Germa…; questions = [SimpleNamespace(pk=1, question='Dietary?'), SimpleNamespace(pk=2, question='…; merged = SimpleNamespace(event=even… | assert 'name' in item_names; assert 'biography' in item_names; assert 'email' in item_names (+6 assert) | L257→L258 (lặp); L257→L274 (thoát vòng lặp); L260→L261 (Đúng); L260→L263 (Sai); L274→L275 (Đúng); L284→L285 (Đúng); L305→L306 (lặp); L305→thoát hàm (thoát vòng lặp); L308→L309 (Đúng); L308→L310 (Sai) | Pass |
| V2-039-WB-02 | P2 | `test_speaker_merge_form_init_omits_picture_and_availability_when_empty` | event = _make_event(); empty_answers = SimpleNamespace(filter=lambda **kwargs: SimpleNamespace(select_related=la…; merged = SimpleNamespace(event=event, name='', biography='', email='', locale='', profile… (+2 thiết lập) | assert form.items == [] | L257→L258 (lặp); L257→L274 (thoát vòng lặp); L260→L261 (Đúng); L260→L263 (Sai); L274→L282 (Sai); L284→L292 (Sai); L305→thoát hàm (thoát vòng lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_039_SpeakerMergeForm___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_039_SpeakerMergeForm___init.py
# U037 (SpeakerMergeForm.__init__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django import forms
from pretalx.person.interfaces.forms import profile as profile_forms
from pretalx.person.models import SpeakerProfile


pytestmark = pytest.mark.unit

class _DummyAvailabilitiesField(forms.Field):
    def __init__(self, *args, **kwargs):
        kwargs.pop("event", None)
        kwargs.pop("instance", None)
        super().__init__(*args, **kwargs)
        self.event = None
        self.instance = None
        self.saved_calls = []

    def set_initial_from_instance(self):
        self.initial = "initial-avail"

    def clean(self, value):
        if value == "invalid-avail":
            raise forms.ValidationError("bad availability")
        return value

    def save(self, speaker, value):
        self.saved_calls.append((speaker, value))

class _DummyAvatarField(forms.Field):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = None
        self.current_picture = None
        self.upload_only = False
        self.widget_data_set = False

    def set_widget_data(self):
        self.widget_data_set = True

def _make_event(*, locales=("en",), named_locales=(("en", "English"),), locale="en"):
    return SimpleNamespace(
        pk=1,
        locale=locale,
        locales=list(locales),
        named_locales=list(named_locales),
        cfp=SimpleNamespace(fields={}, require_availabilities=False),
    )

def _patch_speaker_profile_form_deps(
    monkeypatch,
    *,
    read_only=False,
    field_configuration=None,
    label_map=None,
    suggestions=(),
    with_availabilities=True,
    with_avatar=True,
):
    def fake_super_init(self, *args, **kwargs):
        forms.ModelForm.__init__(self, *args, **kwargs)
        self.read_only = read_only
        self.field_configuration = field_configuration
        if not with_availabilities:
            self.fields.pop("availabilities", None)
        if not with_avatar:
            self.fields.pop("avatar", None)

    monkeypatch.setattr(profile_forms.CfPFormMixin, "__init__", fake_super_init)
    monkeypatch.setattr(
        profile_forms.SpeakerProfileForm,
        "_update_cfp_texts",
        lambda self, field_name: None,
    )
    monkeypatch.setattr(
        profile_forms.SpeakerProfileForm,
        "_reorder_fields",
        lambda self, order: setattr(self, "_reordered", order),
        raising=False,
    )
    monkeypatch.setattr(
        profile_forms,
        "cfp_field_label",
        lambda event, field_name, default=None: (label_map or {}).get(
            field_name, default
        ),
    )
    monkeypatch.setattr(
        profile_forms,
        "other_speaker_profiles",
        lambda instance: SimpleNamespace(
            filter=lambda **kwargs: SimpleNamespace(
                values_list=lambda *args: list(suggestions)
            )
        ),
    )
    monkeypatch.setitem(
        profile_forms.SpeakerProfileForm.base_fields,
        "availabilities",
        _DummyAvailabilitiesField(required=False),
    )
    monkeypatch.setitem(
        profile_forms.SpeakerProfileForm.base_fields,
        "avatar",
        _DummyAvatarField(required=False),
    )


def test_speaker_merge_form_init_populates_diff_items(monkeypatch):
    event = _make_event(
        locales=("en", "de"),
        named_locales=(("en", "English"), ("de", "German")),
    )
    questions = [
        SimpleNamespace(pk=1, question="Dietary?"),
        SimpleNamespace(pk=2, question="T-shirt?"),
        SimpleNamespace(pk=3, question="Travel?"),
    ]
    monkeypatch.setattr(
        profile_forms, "active_questions", lambda ev, target=None: questions
    )
    monkeypatch.setattr(
        profile_forms,
        "cfp_field_label",
        lambda ev, field, default=None: default,
    )

    def make_answers(mapping):
        return SimpleNamespace(
            filter=lambda **kwargs: SimpleNamespace(
                select_related=lambda *args: [
                    SimpleNamespace(question_id=qid, answer_string=ans)
                    for qid, ans in mapping.items()
                ]
            )
        )

    merged = SimpleNamespace(
        event=event,
        name="Merged",
        biography="Bio M",
        email="m@example.com",
        locale="de",
        profile_picture_id=10,
        profile_picture=SimpleNamespace(pk=10),
        availabilities=SimpleNamespace(all=lambda: ["avail-m"]),
        answers=make_answers({1: "Vegan", 2: "M"}),
    )
    survivor = SimpleNamespace(
        event=event,
        name="Survivor",
        biography="Bio S",
        email="s@example.com",
        locale="en",
        profile_picture_id=None,
        profile_picture=None,
        availabilities=SimpleNamespace(all=lambda: []),
        answers=make_answers({1: "Vegetarian"}),
    )

    form = profile_forms.SpeakerMergeForm(merged=merged, survivor=survivor)
    item_names = [item["field"].name for item in form.items]

    assert "name" in item_names
    assert "biography" in item_names
    assert "email" in item_names
    assert "locale" in item_names
    assert "picture" in item_names
    assert "availability" in item_names
    assert "question_1" in item_names
    assert "question_2" in item_names
    assert "question_3" not in item_names


def test_speaker_merge_form_init_omits_picture_and_availability_when_empty(monkeypatch):
    event = _make_event()
    monkeypatch.setattr(profile_forms, "active_questions", lambda ev, target=None: [])
    monkeypatch.setattr(
        profile_forms,
        "cfp_field_label",
        lambda ev, field, default=None: default,
    )

    empty_answers = SimpleNamespace(
        filter=lambda **kwargs: SimpleNamespace(select_related=lambda *args: [])
    )
    merged = SimpleNamespace(
        event=event,
        name="",
        biography="",
        email="",
        locale="",
        profile_picture_id=None,
        profile_picture=None,
        availabilities=SimpleNamespace(all=lambda: []),
        answers=empty_answers,
    )
    survivor = SimpleNamespace(
        event=event,
        name="",
        biography="",
        email="",
        locale="",
        profile_picture_id=None,
        profile_picture=None,
        availabilities=SimpleNamespace(all=lambda: []),
        answers=empty_answers,
    )

    form = profile_forms.SpeakerMergeForm(merged=merged, survivor=survivor)

    assert form.items == []
```
