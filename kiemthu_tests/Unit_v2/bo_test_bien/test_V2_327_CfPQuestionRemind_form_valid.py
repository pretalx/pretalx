"""V2-327 (CfPQuestionRemind.form_valid) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: form.get_speakers(...) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

from django.views.generic import FormView

from pretalx.orga.views import cfp as cfp_module
from pretalx.orga.views.cfp import CfPQuestionRemind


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
