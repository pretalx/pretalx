from types import SimpleNamespace

from pretalx.cfp.flow import CfPFlow
from pretalx.orga.views.cfp import CfPEditorMixin
from pretalx.submission.models import QuestionTarget


def _make_view(steps_dict):
    return SimpleNamespace(
        flow=SimpleNamespace(
            steps_dict=steps_dict,
            get_step_config=lambda sid: {},
        ),
        _get_questions_by_target=lambda target, active: [(target, active)],
        _get_step_fields=lambda step, cfg: ["f1"],
        _get_available_fields=lambda step: ["a1"],
    )


def test_V2_084_C2_branch_step_not_found():
    # Nhánh L896→L897 (Đúng)
    view = _make_view({})
    assert CfPEditorMixin.get_step_context(view, "missing") == {
        "error": "Step not found",
        "step_id": "missing",
    }


def test_V2_084_C2_branch_step_user():
    # Nhánh L896→L899 (Sai), L908→L909 (khớp STEP_USER)
    step = SimpleNamespace(label="User")
    view = _make_view({CfPFlow.STEP_USER: step})
    ctx = CfPEditorMixin.get_step_context(view, CfPFlow.STEP_USER)
    assert ctx["is_static"] is True
    assert ctx["fields"] == []


def test_V2_084_C2_branch_step_questions_loop():
    # Nhánh L908→L912 (không khớp), L912→L913 (khớp STEP_QUESTIONS),
    # L916→L920 (lặp) và L916→L930 (thoát vòng lặp)
    step = SimpleNamespace(label="Questions")
    view = _make_view({CfPFlow.STEP_QUESTIONS: step})
    ctx = CfPEditorMixin.get_step_context(view, CfPFlow.STEP_QUESTIONS)
    assert ctx["is_questions"] is True
    assert ctx["submission_questions"] == [(QuestionTarget.SUBMISSION, True)]
    assert ctx["inactive_speaker_questions"] == [(QuestionTarget.SPEAKER, False)]


def test_V2_084_C2_branch_default_case():
    # Nhánh L912→L926 (không khớp → case _)
    step = SimpleNamespace(label="Info")
    view = _make_view({"info": step})
    ctx = CfPEditorMixin.get_step_context(view, "info")
    assert ctx["is_static"] is False
    assert ctx["fields"] == ["f1"]
    assert ctx["available_fields"] == ["a1"]
