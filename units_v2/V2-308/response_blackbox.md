# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-308` (`ReviewerForProposalForm.__init__`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/forms/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_308_ReviewerForProposalForm___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số bài nộp cần phân công (self.submissions) | Số lượng phần tử (bước nhảy 1) | 3 bài nộp | 0, 1, 2 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Danh sách người đánh giá đã phân công (self.review_mapping).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số bài nộp cần phân công (self.submissions) | P1: rỗng (0 bài nộp và không tạo trường nhập); P2: từ 1 bài nộp trở lên (tạo 1 trường chọn cho mỗi bài) | không có |
| Danh sách người đánh giá đã phân công (self.review_mapping) | P1: có khóa mã bài nộp (lấy danh sách phân công sẵn); P2: không có khóa mã bài nộp (mặc định rỗng) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-308-BB-01` | Phân hoạch | self.submissions: P1 ([]) | submissions=[], review_mapping={"submission_to_assigned_reviewers": {}} | ReviewerForProposalForm.__init__(form) | form._review_choices_by_track == {} và form.fields == {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-308-BB-02` | Phân hoạch | self.submissions: P2; review_mapping: P1 (có khóa) | submissions=[S1(id=10, code="SUB1", title="Talk 1", track="T1")], review_mapping có 10: [101, 102] | ReviewerForProposalForm.__init__(form) | form.fields["SUB1"] là MultipleChoiceField có initial=[101, 102], label="Talk 1", required=False, widget là EnhancedSelectMultiple, choices đúng theo track "T1" | Đúng như kết quả mong đợi | **Pass** |
| `V2-308-BB-03` | Phân hoạch | self.submissions: P2; review_mapping: P2 (không có khóa) | submissions=[S2(id=20, code="SUB2", title="Talk 2", track="T2")], review_mapping không có khóa 20 | ReviewerForProposalForm.__init__(form) | form.fields["SUB2"] có initial == [], label="Talk 2", required=False | Đúng như kết quả mong đợi | **Pass** |
| `V2-308-BB-04` | Biên | len(self.submissions) = 0 (0 lần lặp) | submissions=[] | ReviewerForProposalForm.__init__(form) | len(form.fields) == 0 | Đúng như kết quả mong đợi | **Pass** |
| `V2-308-BB-05` | Cận biên | len(self.submissions) = 1 (1 lần lặp) | submissions=[S1] | ReviewerForProposalForm.__init__(form) | list(form.fields.keys()) == ["SUB1"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-308-BB-06` | Cận biên | len(self.submissions) = 2 (2 lần lặp) | submissions=[S1, S2] | ReviewerForProposalForm.__init__(form) | list(form.fields.keys()) == ["SUB1", "SUB2"] | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_308_ReviewerForProposalForm___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_308_ReviewerForProposalForm___init.py
"""V2-308 (ReviewerForProposalForm.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.submissions
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.review_mapping["submission_to_assigned_reviewers"]
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from django import forms
from pretalx.common.forms.widgets import EnhancedSelectMultiple
from pretalx.orga.forms.review import ReviewAssignmentForm, ReviewerForProposalForm

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _init_form(monkeypatch, *, submissions, mapping, choices_by_track=None):
    choices_map = choices_by_track or {}

    def fake_super_init(self, *args, **kwargs):
        self.submissions = list(submissions)
        self.review_mapping = {"submission_to_assigned_reviewers": dict(mapping)}
        self.fields = {}

    monkeypatch.setattr(ReviewAssignmentForm, "__init__", fake_super_init)
    monkeypatch.setattr(
        ReviewerForProposalForm,
        "get_review_choices_by_track",
        lambda self, track: list(choices_map.get(track, [(1, "Rev 1")])),
    )

    form = ReviewerForProposalForm.__new__(ReviewerForProposalForm)
    ReviewerForProposalForm.__init__(form)
    return form

def test_V2_308_BB_01_empty_submissions(monkeypatch):
    form = _init_form(monkeypatch, submissions=[], mapping={})

    assert form._review_choices_by_track == {}
    assert form.fields == {}

def test_V2_308_BB_02_submission_with_initial_assignments(monkeypatch):
    s1 = SimpleNamespace(id=10, code="SUB1", title="Talk 1", track="T1")
    form = _init_form(
        monkeypatch,
        submissions=[s1],
        mapping={10: [101, 102]},
        choices_by_track={"T1": [(101, "Alice"), (102, "Bob")]},
    )

    field = form.fields["SUB1"]
    assert isinstance(field, forms.MultipleChoiceField)
    assert isinstance(field.widget, EnhancedSelectMultiple)
    assert field.initial == [101, 102]
    assert field.label == "Talk 1"
    assert field.required is False
    assert list(field.choices) == [(101, "Alice"), (102, "Bob")]

def test_V2_308_BB_03_submission_without_mapping_defaults_empty(monkeypatch):
    s2 = SimpleNamespace(id=20, code="SUB2", title="Talk 2", track="T2")
    form = _init_form(monkeypatch, submissions=[s2], mapping={})

    field = form.fields["SUB2"]
    assert field.initial == []
    assert field.label == "Talk 2"
    assert field.required is False

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _init_form_bva(monkeypatch, submissions):
    def fake_super_init(self, *args, **kwargs):
        self.submissions = list(submissions)
        self.review_mapping = {"submission_to_assigned_reviewers": {}}
        self.fields = {}

    monkeypatch.setattr(ReviewAssignmentForm, "__init__", fake_super_init)
    monkeypatch.setattr(
        ReviewerForProposalForm,
        "get_review_choices_by_track",
        lambda self, track: [(1, "Rev")],
    )

    form = ReviewerForProposalForm.__new__(ReviewerForProposalForm)
    ReviewerForProposalForm.__init__(form)
    return form

def test_V2_308_BB_04_boundary_zero_submissions(monkeypatch):
    form = _init_form_bva(monkeypatch, [])
    assert len(form.fields) == 0

def test_V2_308_BB_05_near_boundary_one_submission(monkeypatch):
    s1 = SimpleNamespace(id=1, code="SUB1", title="T1", track=None)
    form = _init_form_bva(monkeypatch, [s1])
    assert list(form.fields.keys()) == ["SUB1"]

def test_V2_308_BB_06_near_boundary_two_submissions(monkeypatch):
    s1 = SimpleNamespace(id=1, code="SUB1", title="T1", track=None)
    s2 = SimpleNamespace(id=2, code="SUB2", title="T2", track=None)
    form = _init_form_bva(monkeypatch, [s1, s2])
    assert list(form.fields.keys()) == ["SUB1", "SUB2"]
```
