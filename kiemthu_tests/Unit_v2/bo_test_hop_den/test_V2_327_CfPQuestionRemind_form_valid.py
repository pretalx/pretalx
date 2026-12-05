"""V2-327 (CfPQuestionRemind.form_valid) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): form.get_speakers(...)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): form.cleaned_data['questions'], form.cleaned_data["questions"]
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
from django.views.generic import FormView
from pretalx.mail.enums import MailTemplateRoles
from pretalx.orga.views import cfp as cfp_module
from pretalx.orga.views.cfp import CfPQuestionRemind

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _setup_stubs(monkeypatch, missing_fn):
    missing_mock = MagicMock(side_effect=missing_fn)
    template_sentinel = object()
    tpl_mock = MagicMock(return_value=template_sentinel)
    render_mock = MagicMock(side_effect=lambda *a, **kw: SimpleNamespace(rendered=kw))
    save_draft_mock = MagicMock()
    recipient_mock = MagicMock(side_effect=lambda p: ("recipient", p))
    parent_resp = object()
    parent_form_valid = MagicMock(return_value=parent_resp)

    monkeypatch.setattr(cfp_module, "missing_questions_for_speaker", missing_mock)
    monkeypatch.setattr(cfp_module, "mail_template_by_role", tpl_mock)
    monkeypatch.setattr(cfp_module, "render_template_to_mail", render_mock)
    monkeypatch.setattr(cfp_module, "save_draft", save_draft_mock)
    monkeypatch.setattr(cfp_module, "Recipient", recipient_mock)
    monkeypatch.setattr(FormView, "form_valid", parent_form_valid)
    return (
        missing_mock,
        tpl_mock,
        render_mock,
        save_draft_mock,
        parent_form_valid,
        parent_resp,
        template_sentinel,
    )

def _make_view():
    event = SimpleNamespace(urls=SimpleNamespace(user_submissions="https://example.com/me/"))
    view = CfPQuestionRemind.__new__(CfPQuestionRemind)
    view.request = SimpleNamespace(event=event)
    return view, event

def test_v2_327_bb_01_empty_people(monkeypatch):
    missing_mock, _, render_mock, save_draft_mock, parent_fv, parent_resp, _ = _setup_stubs(
        monkeypatch, lambda **kw: []
    )
    view, _ = _make_view()
    form = SimpleNamespace(
        get_submissions=MagicMock(return_value=["s1"]),
        get_speakers=MagicMock(return_value=[]),
        get_question_queryset=MagicMock(),
        cleaned_data={"questions": ["q1"]},
    )

    assert view.form_valid(form) is parent_resp
    missing_mock.assert_not_called()
    render_mock.assert_not_called()
    save_draft_mock.assert_not_called()
    parent_fv.assert_called_once_with(form)

def test_v2_327_bb_02_speaker_no_missing_questions(monkeypatch):
    missing_mock, _, render_mock, save_draft_mock, _, parent_resp, _ = _setup_stubs(
        monkeypatch, lambda **kw: []
    )
    view, _ = _make_view()
    p1 = SimpleNamespace(effective_locale="en")
    form = SimpleNamespace(
        get_submissions=MagicMock(return_value=["s1"]),
        get_speakers=MagicMock(return_value=[p1]),
        get_question_queryset=MagicMock(),
        cleaned_data={"questions": ["q1"]},
    )

    assert view.form_valid(form) is parent_resp
    missing_mock.assert_called_once_with(speaker=p1, submissions=["s1"], questions=["q1"])
    form.get_question_queryset.assert_not_called()
    render_mock.assert_not_called()
    save_draft_mock.assert_not_called()

def test_v2_327_bb_03_speaker_with_missing_questions(monkeypatch):
    q1 = SimpleNamespace(question="T-shirt size?")
    q2 = SimpleNamespace(question="Dietary needs?")
    _, tpl_mock, render_mock, save_draft_mock, _, parent_resp, tpl = _setup_stubs(
        monkeypatch, lambda **kw: [q1, q2]
    )
    view, event = _make_view()
    p1 = SimpleNamespace(effective_locale="de")
    form = SimpleNamespace(
        get_submissions=MagicMock(return_value=["s1"]),
        get_speakers=MagicMock(return_value=[p1]),
        get_question_queryset=MagicMock(),
        cleaned_data={"questions": [q1, q2]},
    )

    assert view.form_valid(form) is parent_resp
    tpl_mock.assert_called_once_with(event, MailTemplateRoles.QUESTION_REMINDER)
    render_mock.assert_called_once()
    args, kwargs = render_mock.call_args
    assert args == (tpl,)
    assert kwargs["locale"] == "de"
    assert kwargs["safe_extra_context"]["url"] == "https://example.com/me/"
    assert kwargs["safe_extra_context"]["questions"] == "- T-shirt size?\n- Dietary needs?"
    assert kwargs["context_kwargs"] == {"user": ("recipient", p1)}
    save_draft_mock.assert_called_once()
    assert save_draft_mock.call_args.kwargs == {"to_speakers": [p1]}

def test_v2_327_bb_04_empty_cleaned_questions_falls_back_to_queryset(monkeypatch):
    q_all = SimpleNamespace(question="Bio?")
    missing_mock, _, _, save_draft_mock, _, parent_resp, _ = _setup_stubs(
        monkeypatch, lambda **kw: [q_all]
    )
    view, _ = _make_view()
    p1 = SimpleNamespace(effective_locale="en")
    form = SimpleNamespace(
        get_submissions=MagicMock(return_value=["s1"]),
        get_speakers=MagicMock(return_value=[p1]),
        get_question_queryset=MagicMock(return_value=[q_all]),
        cleaned_data={"questions": []},
    )

    assert view.form_valid(form) is parent_resp
    form.get_question_queryset.assert_called_once_with()
    missing_mock.assert_called_once_with(speaker=p1, submissions=["s1"], questions=[q_all])
    save_draft_mock.assert_called_once()

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _run_with_people(monkeypatch, people):
    q1 = SimpleNamespace(question="Q1")
    monkeypatch.setattr(cfp_module, "missing_questions_for_speaker", MagicMock(return_value=[q1]))
    monkeypatch.setattr(cfp_module, "mail_template_by_role", MagicMock(return_value=object()))
    monkeypatch.setattr(cfp_module, "render_template_to_mail", MagicMock(return_value="MAIL"))
    save_draft_mock = MagicMock()
    monkeypatch.setattr(cfp_module, "save_draft", save_draft_mock)
    monkeypatch.setattr(cfp_module, "Recipient", MagicMock(side_effect=lambda p: p))
    monkeypatch.setattr(FormView, "form_valid", MagicMock(return_value="DONE"))

    view = CfPQuestionRemind.__new__(CfPQuestionRemind)
    view.request = SimpleNamespace(
        event=SimpleNamespace(urls=SimpleNamespace(user_submissions="/me/"))
    )
    form = SimpleNamespace(
        get_submissions=MagicMock(return_value=["s1"]),
        get_speakers=MagicMock(return_value=people),
        get_question_queryset=MagicMock(return_value=[q1]),
        cleaned_data={"questions": [q1]},
    )

    result = view.form_valid(form)
    return result, save_draft_mock

def test_v2_327_bb_05_boundary_zero_speakers(monkeypatch):
    result, save_draft_mock = _run_with_people(monkeypatch, [])
    assert result == "DONE"
    assert save_draft_mock.call_count == 0

def test_v2_327_bb_06_boundary_one_speaker(monkeypatch):
    p1 = SimpleNamespace(effective_locale="en")
    result, save_draft_mock = _run_with_people(monkeypatch, [p1])
    assert result == "DONE"
    assert save_draft_mock.call_count == 1
    assert save_draft_mock.call_args_list[0].kwargs == {"to_speakers": [p1]}

def test_v2_327_bb_07_boundary_two_speakers(monkeypatch):
    p1 = SimpleNamespace(effective_locale="en")
    p2 = SimpleNamespace(effective_locale="fr")
    result, save_draft_mock = _run_with_people(monkeypatch, [p1, p2])
    assert result == "DONE"
    assert save_draft_mock.call_count == 2
    assert save_draft_mock.call_args_list[0].kwargs == {"to_speakers": [p1]}
    assert save_draft_mock.call_args_list[1].kwargs == {"to_speakers": [p2]}
