# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-020` (`FormLoggingMixin.form_valid`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/views/generic.py` (dòng 134–168)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_020_FormLoggingMixin_form_valid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 17`, `E = 23`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-020-WB-01 | `START → 1 → 2 → 4 → EXIT` | L137→L138 (Đúng); L138→L140 (Sai) |
| P2 | V2-020-WB-02 | `START → 1 → 2 → 3 → EXIT` | L137→L138 (Đúng); L138→L139 (Đúng) |
| P3 | V2-020-WB-03 | `START → 1 → 5 → 6 → 7 → 8 → 9 → 10 → 11 → 12 → 13 → 14 → 15 → EXIT` | L137→L142 (Sai); L143→L148 (Đúng); L154→L155 (Đúng); L157→L158 (Đúng); L159→L160 (Đúng); L163→L164 (Đúng) |
| P4 | V2-020-WB-04 | `START → 1 → 5 → 7 → 9 → 15 → EXIT` | L137→L142 (Sai); L143→L151 (Sai); L154→L157 (Sai); L157→L168 (Sai) |
| P5 | V2-020-WB-05 | `START → 1 → 5 → 7 → 8 → 9 → 10 → 12 → 14 → 15 → EXIT` | L137→L142 (Sai); L143→L151 (Sai); L154→L155 (Đúng); L157→L158 (Đúng); L159→L162 (Sai); L163→L167 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-020-WB-01 | P1 | `test_form_logging_mixin_form_valid_skip_logging_without_super` | view = View(); instance = SimpleNamespace(pk=1); form = _make_form(instance=instance) (+1 thiết lập) | assert response.status_code == 302; assert response['Location'] == '/done/'; assert view.object is instance (+1 assert) | L137→L138 (Đúng); L138→L140 (Sai) | Pass |
| V2-020-WB-02 | P2 | `test_form_logging_mixin_form_valid_skip_logging_with_super` | view = View(); form = _make_form() | assert view.form_valid(form, skip_logging=True) == 'super-result' | L137→L138 (Đúng); L138→L139 (Đúng) | Pass |
| V2-020-WB-03 | P3 | `test_form_logging_mixin_form_valid_logs_old_and_new_data_with_super` | success_calls = []; obj = DummyModel(pk=42, adding=False); view = View() (+3 thiết lập) | assert result == 'super-saved'; assert len(success_calls) == 1; assert success_calls[0][0] is view.request (+1 assert) | L137→L142 (Sai); L143→L148 (Đúng); L154→L155 (Đúng); L157→L158 (Đúng); L159→L160 (Đúng); L163→L164 (Đúng) | Pass |
| V2-020-WB-04 | P4 | `test_form_logging_mixin_form_valid_without_super_without_message_and_no_log` | success_calls = []; instance = SimpleNamespace(pk=7); view = View() (+2 thiết lập) | assert response.status_code == 302; assert response['Location'] == '/next/'; assert success_calls == [] | L137→L142 (Sai); L143→L151 (Sai); L154→L157 (Sai); L157→L168 (Sai) | Pass |
| V2-020-WB-05 | P5 | `test_form_logging_mixin_form_valid_logs_without_instance_data` | obj = LogOnlyObject(); view = View(); view.object = obj (+2 thiết lập) | assert result == 'ok'; assert obj.logged == [('.create', {'person': 'carol', 'orga': True})] | L137→L142 (Sai); L143→L151 (Sai); L154→L155 (Đúng); L157→L158 (Đúng); L159→L162 (Sai); L163→L167 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_020_FormLoggingMixin_form_valid.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_020_FormLoggingMixin_form_valid.py
# U062 (FormLoggingMixin.form_valid) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.test import RequestFactory
from pretalx.common.views import generic
from pretalx.common.views.generic import (
    CRUDView,
    CreateOrUpdateView,
    FormLoggingMixin,
    OrgaTableMixin,
)
from pretalx.common.tables.table import PretalxTable


pytestmark = pytest.mark.unit

def _make_form(*, instance=None, changed=True):
    saved = []

    def save():
        saved.append(instance)

    return SimpleNamespace(
        instance=instance,
        save=save,
        has_changed=lambda: changed,
        saved=saved,
    )


def test_form_logging_mixin_form_valid_skip_logging_without_super(monkeypatch):
    class View(FormLoggingMixin):
        action = "create"
        request = RequestFactory().post("/")
        object = None

        def get_success_url(self):
            return "/done/"

    view = View()
    instance = SimpleNamespace(pk=1)
    form = _make_form(instance=instance)

    response = view.form_valid(form, skip_logging=True)

    assert response.status_code == 302
    assert response["Location"] == "/done/"
    assert view.object is instance
    assert form.saved == [instance]


def test_form_logging_mixin_form_valid_skip_logging_with_super():
    class Base:
        def form_valid(self, form):
            return "super-result"

    class View(FormLoggingMixin, Base):
        request = RequestFactory().post("/")
        object = None

    view = View()
    form = _make_form()

    assert view.form_valid(form, skip_logging=True) == "super-result"


def test_form_logging_mixin_form_valid_logs_old_and_new_data_with_super(monkeypatch):
    class Base:
        def form_valid(self, form):
            return "super-saved"

    class DummyModel:
        class objects:
            @staticmethod
            def get(pk):
                return SimpleNamespace(get_instance_data=lambda: {"title": f"old-{pk}"})

        def __init__(self, pk, adding=False):
            self.pk = pk
            self._state = SimpleNamespace(adding=adding)
            self.logged = []

        def get_instance_data(self):
            return {"title": "new"}

        def log_action(self, action, **kwargs):
            self.logged.append((action, kwargs))

    class View(FormLoggingMixin, Base):
        action = "update"
        request = RequestFactory().post("/")
        request.user = "alice"

    success_calls = []
    monkeypatch.setattr(
        generic.messages,
        "success",
        lambda req, msg: success_calls.append((req, msg)),
    )

    obj = DummyModel(pk=42, adding=False)
    view = View()
    view.object = obj
    form = _make_form(instance=obj, changed=True)

    result = view.form_valid(form)

    assert result == "super-saved"
    assert len(success_calls) == 1
    assert success_calls[0][0] is view.request
    assert obj.logged == [
        (
            ".update",
            {
                "person": "alice",
                "orga": True,
                "old_data": {"title": "old-42"},
                "new_data": {"title": "new"},
            },
        )
    ]


def test_form_logging_mixin_form_valid_without_super_without_message_and_no_log(
    monkeypatch,
):
    class View(FormLoggingMixin):
        action = "unknown"
        request = RequestFactory().post("/")
        request.user = "bob"
        object = None

        def get_success_url(self):
            return "/next/"

    success_calls = []
    monkeypatch.setattr(
        generic.messages,
        "success",
        lambda req, msg: success_calls.append((req, msg)),
    )

    instance = SimpleNamespace(pk=7)  # no log_action, no get_instance_data
    view = View()
    form = _make_form(instance=instance, changed=False)

    response = view.form_valid(form)

    assert response.status_code == 302
    assert response["Location"] == "/next/"
    assert success_calls == []


def test_form_logging_mixin_form_valid_logs_without_instance_data(monkeypatch):
    class Base:
        def form_valid(self, form):
            return "ok"

    class LogOnlyObject:
        def __init__(self):
            self.logged = []

        def log_action(self, action, **kwargs):
            self.logged.append((action, kwargs))

    class View(FormLoggingMixin, Base):
        action = "create"
        request = RequestFactory().post("/")
        request.user = "carol"

    monkeypatch.setattr(generic.messages, "success", lambda req, msg: None)

    obj = LogOnlyObject()
    view = View()
    view.object = obj
    form = _make_form(instance=obj, changed=True)

    result = view.form_valid(form)

    assert result == "ok"
    assert obj.logged == [(".create", {"person": "carol", "orga": True})]
```
