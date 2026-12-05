"""V2-084 (CfPEditorMixin.get_step_context) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): step_id, step_config (từ self.flow.get_step_config(step_id))
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.cfp.flow import CfPFlow

from pretalx.orga.views.cfp import CfPEditorMixin

from pretalx.submission.models import QuestionTarget

def _make_view(steps_dict, config_map=None):
    config_map = config_map or {}
    return SimpleNamespace(
        flow=SimpleNamespace(
            steps_dict=steps_dict,
            get_step_config=lambda sid: config_map.get(sid, {}),
        ),
        _get_questions_by_target=lambda target, active: [f"{target}:{active}"],
        _get_step_fields=lambda step, cfg: [f"field:{step.label}"],
        _get_available_fields=lambda step: [f"avail:{step.label}"],
    )

def test_V2_084_BB_01_step_not_found():
    view = _make_view({})
    res = CfPEditorMixin.get_step_context(view, "unknown")
    assert res == {"error": "Step not found", "step_id": "unknown"}

def test_V2_084_BB_02_step_user_with_config_override():
    step = SimpleNamespace(label="User")
    view = _make_view(
        {CfPFlow.STEP_USER: step},
        {CfPFlow.STEP_USER: {"title": "Custom User", "text": "Intro"}},
    )
    ctx = CfPEditorMixin.get_step_context(view, CfPFlow.STEP_USER)
    assert ctx["step_id"] == CfPFlow.STEP_USER
    assert ctx["step"] is step
    assert ctx["step_title"] == "Custom User"
    assert ctx["step_text"] == "Intro"
    assert ctx["is_static"] is True
    assert ctx["fields"] == []
    assert ctx["available_fields"] == []

def test_V2_084_BB_03_step_questions_populates_all_targets():
    step = SimpleNamespace(label="Questions")
    view = _make_view({CfPFlow.STEP_QUESTIONS: step})
    ctx = CfPEditorMixin.get_step_context(view, CfPFlow.STEP_QUESTIONS)
    assert ctx["step_title"] == "Questions"
    assert ctx["step_text"] == ""
    assert ctx["is_questions"] is True
    assert ctx["fields"] == []
    assert ctx["available_fields"] == []
    assert ctx["submission_questions"] == [f"{QuestionTarget.SUBMISSION}:True"]
    assert ctx["inactive_submission_questions"] == [f"{QuestionTarget.SUBMISSION}:False"]
    assert ctx["speaker_questions"] == [f"{QuestionTarget.SPEAKER}:True"]
    assert ctx["inactive_speaker_questions"] == [f"{QuestionTarget.SPEAKER}:False"]

def test_V2_084_BB_04_other_step_uses_default_case_and_fallback_attrs():
    step = SimpleNamespace(label="Info", _title="Info Title", _text="Info Text")
    view = _make_view({"info": step})
    ctx = CfPEditorMixin.get_step_context(view, "info")
    assert ctx["step_title"] == "Info Title"
    assert ctx["step_text"] == "Info Text"
    assert ctx["is_static"] is False
    assert ctx["fields"] == ["field:Info"]
    assert ctx["available_fields"] == ["avail:Info"]
