# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-006` (`WriteSessionMailForm.clean`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/mail/interfaces/forms/compose.py` (dòng 169–248)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_006_WriteSessionMailForm_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 29`, `E = 40`, `V(G) = 13`, `C2 = 24/24 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-006-WB-01 | `START → 1 → 2 → EXIT` | L174→L175 (Đúng) |
| P2 | V2-006-WB-02 | `START → 1 → 3 → 4 → 6 → 7 → 8 → 9 → 10 → 11 → 12 → 13 → 11 → 16 → 17 → 18 → 19 → 22 → 23 → 24 → 25 → 26 → 23 → 27 → EXIT ; START → 1 → 3 → 4 → 6 → 7 → 8 → 9 → 10 → 11 → 12 → 15 → 11 → 16 → 17 → 18 → 19 → 22 → 23 → 24 → 26 → 23 → 27 → EXIT ; START → 1 → 3 → 4 → 6 → 7 → 8 → 9 → 10 → 11 → 12 → 13 → 14 → 13 → 11 → 16 → 17 → 18 → 19 → 22 → 23 → 24 → 25 → 26 → 23 → 27 → EXIT` | L174→L181 (Sai); L181→L182 (Đúng); L188→L189 (Đúng); L197→L198 (Đúng); L209→L210 (lặp); L209→L223 (thoát vòng lặp); L212→L213 (Đúng); L212→L219 (Sai); L213→L209 (thoát vòng lặp); L213→L214 (lặp); L223→L224 (Đúng); L228→L229 (khớp); L236→L237 (lặp); L236→L242 (thoát vòng lặp); L238→L239 (Đúng); L238→L240 (Sai) |
| P3 | V2-006-WB-03 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 10 → 11 → 12 → 15 → 11 → 16 → 18 → 20 → 21 → 22 → 23 → 24 → 26 → 23 → 27 → EXIT` | L174→L181 (Sai); L181→L186 (Sai); L188→L189 (Đúng); L197→L208 (Sai); L209→L210 (lặp); L209→L223 (thoát vòng lặp); L212→L219 (Sai); L223→L226 (Sai); L228→L230 (không khớp); L230→L231 (khớp); L236→L237 (lặp); L236→L242 (thoát vòng lặp); L238→L240 (Sai) |
| P4 | V2-006-WB-04 | `START → 1 → 3 → 5 → 6 → 8 → 10 → 11 → 16 → 17 → 18 → 20 → 22 → 23 → 24 → 25 → 26 → 23 → 27 → EXIT` | L174→L181 (Sai); L181→L186 (Sai); L188→L196 (Sai); L197→L208 (Sai); L209→L223 (thoát vòng lặp); L223→L224 (Đúng); L228→L230 (không khớp); L230→L232 (không khớp); L236→L237 (lặp); L236→L242 (thoát vòng lặp); L238→L239 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-006-WB-01 | P1 | `test_write_session_mail_form_clean_requires_filter_or_explicit_recipients` | form = _make_form(monkeypatch, has_filters=False, cleaned_data={'submissions': [], 'speak…; form.clean() | Ném ngoại lệ (pytest.raises(forms.ValidationError)) | L174→L175 (Đúng) | Pass |
| V2-006-WB-02 | P2 | `test_write_session_mail_form_clean_filters_schedule_slots_and_managed_exclude` | managed = _make_speaker(1, user_id=None, effective_email='m@example.com'); account_no_email = _make_speaker(2, user_id=10, effective_email=''); account_with_email = _make_speaker(3, user_id=11, effective_email='a@exampl… | assert result is form.cleaned_data; assert sub_with_slots.event is form.event; assert sub_without_slots.event is form.event (+6 assert) | L174→L181 (Sai); L181→L182 (Đúng); L188→L189 (Đúng); L197→L198 (Đúng); L209→L210 (lặp); L209→L223 (thoát vòng lặp); L212→L213 (Đúng); L212→L219 (Sai); L213→L209 (thoát vòng lặp); L213→L214 (lặp); L223→L224 (Đúng); L228→L229 (khớp); L236→L237 (lặp); L236→L242 (thoát vòng lặp); L238→L239 (Đúng); L238→L240 (Sai) | Pass |
| V2-006-WB-03 | P3 | `test_write_session_mail_form_clean_without_filters_or_schedule_and_managed_only` | managed = _make_speaker(1, user_id=None, effective_email='m@example.com'); account = _make_speaker(2, user_id=20, effective_email='a@example.com'); sub = SimpleNamespace(sorted_speakers=[managed, account]) (+2 thiết lập) | assert form._recipients == [{'submission': sub, 'speaker': managed}]; assert form.unreachable_recipients == [] | L174→L181 (Sai); L181→L186 (Sai); L188→L189 (Đúng); L197→L208 (Sai); L209→L210 (lặp); L209→L223 (thoát vòng lặp); L212→L219 (Sai); L223→L226 (Sai); L228→L230 (không khớp); L230→L231 (khớp); L236→L237 (lặp); L236→L242 (thoát vòng lặp); L238→L240 (Sai) | Pass |
| V2-006-WB-04 | P4 | `test_write_session_mail_form_clean_with_added_speakers_only_and_no_narrowing` | speaker = _make_speaker(1, user_id=None, effective_email=''); form = _make_form(monkeypatch, has_filters=False, cleaned_data={'submissions': None, 'spe…; form.clean() | assert form._recipients == [{'speaker': speaker}]; assert form.unreachable_recipients == [speaker] | L174→L181 (Sai); L181→L186 (Sai); L188→L196 (Sai); L197→L208 (Sai); L209→L223 (thoát vòng lặp); L223→L224 (Đúng); L228→L230 (không khớp); L230→L232 (không khớp); L236→L237 (lặp); L236→L242 (thoát vòng lặp); L238→L239 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_006_WriteSessionMailForm_clean.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_006_WriteSessionMailForm_clean.py
# U013 (WriteSessionMailForm.clean) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django import forms
from pretalx.mail.interfaces.forms.compose import WriteMailBaseForm, WriteSessionMailForm


pytestmark = pytest.mark.unit

class _DummySubmissionQuery:
    def __init__(self, items=None):
        self._items = list(items or [])
        self.select_related_args = []
        self.prefetches = []
        self.filter_kwargs = None

    def select_related(self, *args):
        self.select_related_args.append(args)
        return self

    def with_sorted_speakers(self):
        return self

    def prefetch_related(self, *args):
        self.prefetches.extend(args)
        return self

    def filter(self, **kwargs):
        self.filter_kwargs = kwargs
        return self

    def none(self):
        return _DummySubmissionQuery([])

    def __or__(self, other):
        return _DummySubmissionQuery(self._items + list(other._items))

    def __iter__(self):
        return iter(self._items)

def _make_speaker(pk, *, user_id=None, effective_email="speaker@example.com"):
    return SimpleNamespace(pk=pk, user_id=user_id, effective_email=effective_email)

def _make_form(
    monkeypatch,
    *,
    has_filters=False,
    filtered_submissions=None,
    specific_submissions=None,
    current_schedule=None,
    cleaned_data=None,
):
    form = object.__new__(WriteSessionMailForm)
    form.has_filters = has_filters
    form.filtered_submissions = filtered_submissions or _DummySubmissionQuery()
    form.cleaned_data = cleaned_data or {}
    form.event = SimpleNamespace(
        submissions=_DummySubmissionQuery(specific_submissions),
        current_schedule=current_schedule,
    )
    monkeypatch.setattr(WriteMailBaseForm, "clean", lambda self: self.cleaned_data)
    monkeypatch.setattr(
        form,
        "_submissionless_placeholder_recipients",
        lambda data, recipients: ["subless"],
    )
    monkeypatch.setattr(
        form,
        "_account_link_warning",
        lambda data, recipients: (["acct_ph"], ["acct_rec"]),
    )
    return form


def test_write_session_mail_form_clean_requires_filter_or_explicit_recipients(
    monkeypatch,
):
    form = _make_form(
        monkeypatch,
        has_filters=False,
        cleaned_data={"submissions": [], "speakers": []},
    )

    with pytest.raises(forms.ValidationError):
        form.clean()


def test_write_session_mail_form_clean_filters_schedule_slots_and_managed_exclude(
    monkeypatch,
):
    managed = _make_speaker(1, user_id=None, effective_email="m@example.com")
    account_no_email = _make_speaker(2, user_id=10, effective_email="")
    account_with_email = _make_speaker(3, user_id=11, effective_email="a@example.com")

    sub_with_slots = SimpleNamespace(
        current_schedule_slots=["slot1"],
        sorted_speakers=[managed, account_no_email],
    )
    sub_without_slots = SimpleNamespace(
        current_schedule_slots=[],
        sorted_speakers=[account_no_email, account_with_email],
    )
    schedule = SimpleNamespace(talks=_DummySubmissionQuery())

    form = _make_form(
        monkeypatch,
        has_filters=True,
        filtered_submissions=_DummySubmissionQuery([sub_with_slots]),
        specific_submissions=[sub_without_slots],
        current_schedule=schedule,
        cleaned_data={
            "submissions": ["SUB1"],
            "speakers": [account_no_email],
            "managed_recipients": "exclude",
        },
    )

    result = form.clean()

    assert result is form.cleaned_data
    assert sub_with_slots.event is form.event
    assert sub_without_slots.event is form.event
    assert all(entry["speaker"].user_id for entry in form._recipients)
    assert any("slot" in entry for entry in form._recipients)
    assert form.unreachable_recipients == [account_no_email]
    assert form.submissionless_placeholder_recipients == ["subless"]
    assert form.account_link_placeholders == ["acct_ph"]
    assert form.account_link_recipients == ["acct_rec"]


def test_write_session_mail_form_clean_without_filters_or_schedule_and_managed_only(
    monkeypatch,
):
    managed = _make_speaker(1, user_id=None, effective_email="m@example.com")
    account = _make_speaker(2, user_id=20, effective_email="a@example.com")
    sub = SimpleNamespace(sorted_speakers=[managed, account])

    form = _make_form(
        monkeypatch,
        has_filters=False,
        specific_submissions=[sub],
        current_schedule=None,
        cleaned_data={
            "submissions": ["SUB1"],
            "speakers": [],
            "managed_recipients": "only",
        },
    )

    form.clean()

    assert form._recipients == [{"submission": sub, "speaker": managed}]
    assert form.unreachable_recipients == []


def test_write_session_mail_form_clean_with_added_speakers_only_and_no_narrowing(
    monkeypatch,
):
    speaker = _make_speaker(1, user_id=None, effective_email="")
    form = _make_form(
        monkeypatch,
        has_filters=False,
        cleaned_data={
            "submissions": None,
            "speakers": [speaker],
            "managed_recipients": "all",
        },
    )

    form.clean()

    assert form._recipients == [{"speaker": speaker}]
    assert form.unreachable_recipients == [speaker]
```
