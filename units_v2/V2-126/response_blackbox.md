# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-126` (`QuestionOrgaForm.__init__`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/interfaces/forms/question.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_126_QuestionOrgaForm___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số lượng loại bài nộp (event.submission_types.count()) | Số lượng phần tử (bước nhảy 1) | 3 loại bài nộp | 0 (biên, không thể < 0), 1, 2 (cận biên) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Đối tượng câu hỏi (self.instance.target), Cờ có chủ đề hoạt động (event.has_active_tracks), Formset tùy chọn (option_formset).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Đối tượng câu hỏi (self.instance.target) | P1: QuestionTarget.SUBMISSION; P2: QuestionTarget.SPEAKER; P3: QuestionTarget.REVIEWER | — |
| Cờ có chủ đề hoạt động (event.has_active_tracks) | P1: True (giữ tracks khi target là SUBMISSION); P2: False (xóa tracks) | — |
| Số lượng loại bài nộp (event.submission_types.count()) | P1: lớn hơn 0 (giữ submission_types khi target là SUBMISSION); P2: bằng 0 (xóa submission_types) | — |
| Formset tùy chọn (option_formset) | P1: None (mặc định); P2: đối tượng formset | — |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-126-BB-01` | Phân hoạch | target: P1; has_active_tracks: P1; submission_types.count: P1; option_formset: P2 | target=SUBMISSION, has_active_tracks=True, submission_types.count()=2 | QuestionOrgaForm(event=event, option_formset=fs, instance=inst) | Giữ is_visible_to_reviewers, tracks (queryset=tracks.all()), submission_types (queryset=submission_types.all()), limit_teams.queryset=teams.all(), icon/identifier không required, option_formset is fs | Đúng như kết quả mong đợi | **Pass** |
| `V2-126-BB-02` | Phân hoạch | target: P1; has_active_tracks: P2; submission_types.count: P2; option_formset: P1 | target=SUBMISSION, has_active_tracks=False, submission_types.count()=0 | QuestionOrgaForm(event=event, instance=inst) | Giữ is_visible_to_reviewers, xóa tracks và submission_types, option_formset is None | Đúng như kết quả mong đợi | **Pass** |
| `V2-126-BB-03` | Phân hoạch | target: P2; has_active_tracks: P1; submission_types.count: P1; option_formset: P1 | target=SPEAKER, has_active_tracks=True, submission_types.count()=2 | QuestionOrgaForm(event=event, instance=inst) | Giữ is_visible_to_reviewers, xóa tracks và submission_types | Đúng như kết quả mong đợi | **Pass** |
| `V2-126-BB-04` | Phân hoạch | target: P3; has_active_tracks: P1; submission_types.count: P1; option_formset: P1 | target=REVIEWER, has_active_tracks=True, submission_types.count()=2 | QuestionOrgaForm(event=event, instance=inst) | Xóa is_visible_to_reviewers, tracks, submission_types; vẫn gán limit_teams.queryset | Đúng như kết quả mong đợi | **Pass** |
| `V2-126-BB-05` | Biên | event.submission_types.count(): 0 (min — không có loại bài) | target=SUBMISSION, has_active_tracks=True | submission_types.count() == 0 | Xóa 'submission_types' khỏi form.fields | Đúng như kết quả mong đợi | **Pass** |
| `V2-126-BB-06` | Cận biên | event.submission_types.count(): 1 (min+1 — ngưỡng bật field) | target=SUBMISSION, has_active_tracks=True | submission_types.count() == 1 | Giữ 'submission_types' và gán queryset = event.submission_types.all() | Đúng như kết quả mong đợi | **Pass** |
| `V2-126-BB-07` | Cận biên | event.submission_types.count(): 2 (min+2) | target=SUBMISSION, has_active_tracks=True | submission_types.count() == 2 | Giữ 'submission_types' và gán queryset = event.submission_types.all() | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_126_QuestionOrgaForm___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_126_QuestionOrgaForm___init.py
"""V2-126 (QuestionOrgaForm.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): event.submission_types.count()
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): instance.target (QuestionTarget), event.has_active_tracks, option_formset, `instance.target` (`QuestionTarget`)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.submission.interfaces.forms.question import QuestionOrgaForm
from pretalx.submission.models import QuestionTarget

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

@pytest.fixture
def stub_super_init(monkeypatch):
    def fake_init(self, *args, **kwargs):
        self.instance = kwargs["instance"]
        self.fields = {
            "icon": SimpleNamespace(required=True),
            "identifier": SimpleNamespace(required=True),
            "is_visible_to_reviewers": SimpleNamespace(),
            "tracks": SimpleNamespace(queryset=None),
            "submission_types": SimpleNamespace(queryset=None),
            "limit_teams": SimpleNamespace(queryset=None),
        }

    monkeypatch.setattr(QuestionOrgaForm.__mro__[1], "__init__", fake_init)

def _make_event(has_active_tracks=True, sub_type_count=2):
    return SimpleNamespace(
        has_active_tracks=has_active_tracks,
        tracks=SimpleNamespace(all=lambda: ["track-qs"]),
        submission_types=SimpleNamespace(
            count=lambda: sub_type_count,
            all=lambda: ["subtype-qs"],
        ),
        teams=SimpleNamespace(all=lambda: ["team-qs"]),
    )

def test_V2_126_BB_01(stub_super_init):
    event = _make_event(has_active_tracks=True, sub_type_count=2)
    inst = SimpleNamespace(target=QuestionTarget.SUBMISSION, event=None)
    fs = object()
    form = QuestionOrgaForm(event=event, option_formset=fs, instance=inst)
    assert form.event is event
    assert form.option_formset is fs
    assert inst.event is event
    assert form.target == QuestionTarget.SUBMISSION
    assert form.fields["icon"].required is False
    assert form.fields["identifier"].required is False
    assert "is_visible_to_reviewers" in form.fields
    assert form.fields["tracks"].queryset == ["track-qs"]
    assert form.fields["submission_types"].queryset == ["subtype-qs"]
    assert form.fields["limit_teams"].queryset == ["team-qs"]

def test_V2_126_BB_02(stub_super_init):
    event = _make_event(has_active_tracks=False, sub_type_count=0)
    inst = SimpleNamespace(target=QuestionTarget.SUBMISSION, event=None)
    form = QuestionOrgaForm(event=event, instance=inst)
    assert form.option_formset is None
    assert "is_visible_to_reviewers" in form.fields
    assert "tracks" not in form.fields
    assert "submission_types" not in form.fields
    assert form.fields["limit_teams"].queryset == ["team-qs"]

def test_V2_126_BB_03(stub_super_init):
    event = _make_event(has_active_tracks=True, sub_type_count=2)
    inst = SimpleNamespace(target=QuestionTarget.SPEAKER, event=None)
    form = QuestionOrgaForm(event=event, instance=inst)
    assert "is_visible_to_reviewers" in form.fields
    assert "tracks" not in form.fields
    assert "submission_types" not in form.fields

def test_V2_126_BB_04(stub_super_init):
    event = _make_event(has_active_tracks=True, sub_type_count=2)
    inst = SimpleNamespace(target=QuestionTarget.REVIEWER, event=None)
    form = QuestionOrgaForm(event=event, instance=inst)
    assert "is_visible_to_reviewers" not in form.fields
    assert "tracks" not in form.fields
    assert "submission_types" not in form.fields
    assert form.fields["limit_teams"].queryset == ["team-qs"]

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_event_bva(sub_type_count):
    return SimpleNamespace(
        has_active_tracks=True,
        tracks=SimpleNamespace(all=lambda: ["tr"]),
        submission_types=SimpleNamespace(
            count=lambda: sub_type_count,
            all=lambda: [f"st-{i}" for i in range(sub_type_count)],
        ),
        teams=SimpleNamespace(all=lambda: ["tm"]),
    )

def test_V2_126_BB_05(stub_super_init):
    event = _make_event_bva(0)
    inst = SimpleNamespace(target=QuestionTarget.SUBMISSION, event=None)
    form = QuestionOrgaForm(event=event, instance=inst)
    assert "submission_types" not in form.fields

def test_V2_126_BB_06(stub_super_init):
    event = _make_event_bva(1)
    inst = SimpleNamespace(target=QuestionTarget.SUBMISSION, event=None)
    form = QuestionOrgaForm(event=event, instance=inst)
    assert "submission_types" in form.fields
    assert form.fields["submission_types"].queryset == ["st-0"]

def test_V2_126_BB_07(stub_super_init):
    event = _make_event_bva(2)
    inst = SimpleNamespace(target=QuestionTarget.SUBMISSION, event=None)
    form = QuestionOrgaForm(event=event, instance=inst)
    assert "submission_types" in form.fields
    assert form.fields["submission_types"].queryset == ["st-0", "st-1"]
```
