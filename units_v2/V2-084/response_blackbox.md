# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-084` (`CfPEditorMixin.get_step_context`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/cfp.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_084_CfPEditorMixin_get_step_context.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Step_id | P1: CfPFlow.STEP_USER → bước tĩnh (is_static=True); P2: CfPFlow.STEP_QUESTIONS → bước câu hỏi (is_questions=True + 4 danh sách câu hỏi); P3: step_id hợp lệ khác (vd "info") → bước động (is_static=False, nạp fields & available_fields) | P4: step_id không có trong self.flow.steps_dict → {"error": "Step not found", "step_id": step_id} |
| Step_config (từ self.flow.get_step_config(step_id)) | P1: Có khóa "title" và "text" → dùng giá trị trong config; P2: Không có khóa "title"/"text" → fallback sang step._title/step.label và step._text/"" | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-084-BB-01` | Phân hoạch | step_id: P4 (không tồn tại) | flow.steps_dict = {} | CfPEditorMixin.get_step_context(view, "unknown") | {"error": "Step not found", "step_id": "unknown"} | Đúng như kết quả mong đợi | **Pass** |
| `V2-084-BB-02` | Phân hoạch | step_id: P1 (STEP_USER); step_config: P1 (có title/text) | steps_dict chứa STEP_USER, step_config={"title": "Custom User", "text": "Intro"} | CfPEditorMixin.get_step_context(view, CfPFlow.STEP_USER) | step_title == "Custom User", step_text == "Intro", is_static is True, fields == [], available_fields == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-084-BB-03` | Phân hoạch | step_id: P2 (STEP_QUESTIONS); step_config: P2 (fallback step.label & """") | steps_dict chứa STEP_QUESTIONS, step_config={} | CfPEditorMixin.get_step_context(view, CfPFlow.STEP_QUESTIONS) | is_questions is True, fields == [], available_fields == [], đầy đủ 4 khóa câu hỏi active/inactive cho submission và speaker | Đúng như kết quả mong đợi | **Pass** |
| `V2-084-BB-04` | Phân hoạch | step_id: P3 ("info"); step_config: P2 (fallback _title/_text) | steps_dict chứa "info" có _title="Info Title", _text="Info Text", step_config={} | CfPEditorMixin.get_step_context(view, "info") | step_title == "Info Title", step_text == "Info Text", is_static is False, fields và available_fields lấy từ helper tương ứng | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_084_CfPEditorMixin_get_step_context.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_084_CfPEditorMixin_get_step_context.py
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
```
