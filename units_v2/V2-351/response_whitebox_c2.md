# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-351` (`SubmissionDelete.action_object_name`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/submission.py` (dòng 331–334)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_351_SubmissionDelete_action_object_name.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-351-WB-01 | `START → 1 → 2 → EXIT ; START → 1 → 3 → EXIT` | L332→L333 (Đúng); L332→L334 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-351-WB-01 | P1 | `test_submission_delete_action_object_name` | view = SubmissionDelete(); view.object = SimpleNamespace(title='My Talk'); view.use_confirm_dialog = True (+1 thiết lập) | assert view.action_object_name == 'My Talk'; assert view.action_object_name == '' | L332→L333 (Đúng); L332→L334 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_351_SubmissionDelete_action_object_name.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_351_SubmissionDelete_action_object_name.py
# U380 (SubmissionDelete.action_object_name) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.db import transaction
from django.test import RequestFactory
from pretalx.orga.views import submission as submission_views
from pretalx.orga.views.submission import (
    Anonymise,
    SubmissionContent,
    SubmissionDelete,
    SubmissionSpeakersReorder,
)


pytestmark = pytest.mark.unit

@pytest.fixture
def noop_atomic(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *args: None)

def _make_submission_content_view(
    monkeypatch,
    *,
    created=True,
    speaker_form=None,
    questions_valid=True,
    questions_changed=False,
    formset=None,
    permission_action="create",
):
    rf = RequestFactory()
    request = rf.post("/orga/submissions/new/")
    request.event = SimpleNamespace(pk=1)
    request.user = SimpleNamespace(pk=2)

    view = SubmissionContent()
    view.request = request
    view.args = ()
    view.kwargs = {}
    view.new_speaker_form = speaker_form
    view._questions_form = SimpleNamespace(
        is_valid=lambda: questions_valid,
        serialize_answers=lambda: {"q": "a"},
        save=lambda submission: None,
        has_changed=lambda: questions_changed,
    )
    view._formset = formset
    view.permission_action = permission_action
    view.get_success_url = lambda: "/orga/submissions/SUB1/"
    view.form_invalid = lambda form: ("invalid", form)
    view.get = lambda req, *args, **kwargs: ("get-fallback",)

    error_msgs = []
    success_msgs = []
    monkeypatch.setattr(
        submission_views.messages,
        "error",
        lambda req, msg: error_msgs.append(str(msg)),
    )
    monkeypatch.setattr(
        submission_views.messages,
        "success",
        lambda req, msg: success_msgs.append(str(msg)),
    )

    logged = []
    instance = SimpleNamespace(
        pk=None if created else 42,
        _state=SimpleNamespace(adding=created),
        event=None,
        get_instance_data=lambda: {"title": "Talk"},
        log_action=lambda *args, **kwargs: logged.append((args, kwargs)),
    )
    form = SimpleNamespace(
        instance=instance,
        cleaned_data={"tags": ["t1"]},
        scheduling_kwargs=lambda: None,
        has_changed=lambda: False,
    )
    return view, form, error_msgs, success_msgs, logged


def test_submission_delete_action_object_name():
    view = SubmissionDelete()
    view.object = SimpleNamespace(title="My Talk")

    view.use_confirm_dialog = True
    assert view.action_object_name == "My Talk"

    view.use_confirm_dialog = False
    assert view.action_object_name == ""
```
