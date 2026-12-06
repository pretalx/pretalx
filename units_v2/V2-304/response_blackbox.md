# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-304` (`WriteTeamsMailForm.__init__`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/mail/interfaces/forms/compose.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_304_WriteTeamsMailForm___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số lượng nhóm đánh giá (reviewer_teams) | Số lượng phần tử (bước nhảy 1) | 2 nhóm | 0, 1 (không thể < 0) |
| Số lượng nhóm khác (other_teams) | Số lượng phần tử (bước nhảy 1) | 2 nhóm | 0, 1 (không thể < 0) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số lượng nhóm đánh giá (reviewer_teams) | P1: từ 1 nhóm trở lên; P2: rỗng (0 nhóm) | không có |
| Số lượng nhóm khác (other_teams) | P1: từ 1 nhóm trở lên; P2: rỗng (0 nhóm) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-304-BB-01` | Phân hoạch | reviewer_teams: P1; other_teams: P1 | reviewer_teams=[R1, R2], other_teams=[O1]; self.fields có "skip_queue" và "recipients" | WriteTeamsMailForm.__init__(form) | "skip_queue" bị xóa khỏi self.fields; recipients.choices gồm 2 optgroup ("Reviewers", [(1, "R1"), (2, "R2")]) và ("Other teams", [(3, "O1")]) | Đúng như kết quả mong đợi | **Pass** |
| `V2-304-BB-02` | Phân hoạch | reviewer_teams: P2; other_teams: P1 | reviewer_teams=[], other_teams=[O1, O2], teams.all()=[O1, O2] | WriteTeamsMailForm.__init__(form) | "skip_queue" bị xóa; recipients.choices là danh sách phẳng [(3, "O1"), (4, "O2")] | Đúng như kết quả mong đợi | **Pass** |
| `V2-304-BB-03` | Phân hoạch | reviewer_teams: P1; other_teams: P2 | reviewer_teams=[R1], other_teams=[], teams.all()=[R1] | WriteTeamsMailForm.__init__(form) | "skip_queue" bị xóa; recipients.choices là danh sách phẳng [(1, "R1")] | Đúng như kết quả mong đợi | **Pass** |
| `V2-304-BB-04` | Phân hoạch | reviewer_teams: P2; other_teams: P2 | reviewer_teams=[], other_teams=[], teams.all()=[] | WriteTeamsMailForm.__init__(form) | "skip_queue" bị xóa; recipients.choices == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-304-BB-05` | Biên | len(reviewer_teams) = 0 (với len(other_teams) = 1) | reviewer_teams=[], other_teams=[O1], teams.all()=[O1] | WriteTeamsMailForm.__init__(form) | recipients.choices == [(10, "O1")] (không tách optgroup) | Đúng như kết quả mong đợi | **Pass** |
| `V2-304-BB-06` | Biên | len(other_teams) = 0 (với len(reviewer_teams) = 1) | reviewer_teams=[R1], other_teams=[], teams.all()=[R1] | WriteTeamsMailForm.__init__(form) | recipients.choices == [(1, "R1")] (không tách optgroup) | Đúng như kết quả mong đợi | **Pass** |
| `V2-304-BB-07` | Cận biên | len(reviewer_teams) = 1, len(other_teams) = 1 (0+1 ở cả hai tập) | reviewer_teams=[R1], other_teams=[O1] | WriteTeamsMailForm.__init__(form) | recipients.choices tách thành 2 optgroup: Reviewers có [(1, "R1")], Other teams có [(10, "O1")] | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_304_WriteTeamsMailForm___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_304_WriteTeamsMailForm___init.py
"""V2-304 (WriteTeamsMailForm.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): reviewer_teams (event_reviewer_teams(self.event)), other_teams (self.event.teams.exclude(is_reviewer=True)), `reviewer_teams` (`event_reviewer_teams(self.event)`), `other_teams` (`self.event.teams.exclude(is_reviewer=True)`)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.mail.interfaces.forms import compose as compose_module
from pretalx.mail.interfaces.forms.compose import WriteMailBaseForm, WriteTeamsMailForm

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _init_form(monkeypatch, *, reviewer_teams, other_teams, all_teams=None):
    all_list = list(all_teams) if all_teams is not None else list(reviewer_teams) + list(other_teams)
    teams_manager = SimpleNamespace(
        exclude=lambda **kwargs: list(other_teams),
        all=lambda: list(all_list),
    )
    event = SimpleNamespace(teams=teams_manager)

    def fake_super_init(self, *args, **kwargs):
        self.event = event
        self.fields = {
            "skip_queue": SimpleNamespace(),
            "recipients": SimpleNamespace(choices=[]),
        }

    monkeypatch.setattr(WriteMailBaseForm, "__init__", fake_super_init)
    monkeypatch.setattr(compose_module, "event_reviewer_teams", lambda ev: list(reviewer_teams))

    form = WriteTeamsMailForm.__new__(WriteTeamsMailForm)
    WriteTeamsMailForm.__init__(form)
    return form

def test_V2_304_BB_01_both_reviewer_and_other_teams(monkeypatch):
    r1 = SimpleNamespace(pk=1, name="R1")
    r2 = SimpleNamespace(pk=2, name="R2")
    o1 = SimpleNamespace(pk=3, name="O1")

    form = _init_form(monkeypatch, reviewer_teams=[r1, r2], other_teams=[o1])

    assert "skip_queue" not in form.fields
    choices = form.fields["recipients"].choices
    assert len(choices) == 2
    assert str(choices[0][0]) == "Reviewers"
    assert choices[0][1] == [(1, "R1"), (2, "R2")]
    assert str(choices[1][0]) == "Other teams"
    assert choices[1][1] == [(3, "O1")]

def test_V2_304_BB_02_only_other_teams(monkeypatch):
    o1 = SimpleNamespace(pk=3, name="O1")
    o2 = SimpleNamespace(pk=4, name="O2")

    form = _init_form(monkeypatch, reviewer_teams=[], other_teams=[o1, o2], all_teams=[o1, o2])

    assert "skip_queue" not in form.fields
    assert form.fields["recipients"].choices == [(3, "O1"), (4, "O2")]

def test_V2_304_BB_03_only_reviewer_teams(monkeypatch):
    r1 = SimpleNamespace(pk=1, name="R1")

    form = _init_form(monkeypatch, reviewer_teams=[r1], other_teams=[], all_teams=[r1])

    assert "skip_queue" not in form.fields
    assert form.fields["recipients"].choices == [(1, "R1")]

def test_V2_304_BB_04_no_teams(monkeypatch):
    form = _init_form(monkeypatch, reviewer_teams=[], other_teams=[], all_teams=[])

    assert "skip_queue" not in form.fields
    assert form.fields["recipients"].choices == []

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _init_form_bva(monkeypatch, *, reviewer_teams, other_teams):
    all_list = list(reviewer_teams) + list(other_teams)
    event = SimpleNamespace(
        teams=SimpleNamespace(
            exclude=lambda **kwargs: list(other_teams),
            all=lambda: list(all_list),
        )
    )

    def fake_super_init(self, *args, **kwargs):
        self.event = event
        self.fields = {
            "skip_queue": SimpleNamespace(),
            "recipients": SimpleNamespace(choices=[]),
        }

    monkeypatch.setattr(WriteMailBaseForm, "__init__", fake_super_init)
    monkeypatch.setattr(compose_module, "event_reviewer_teams", lambda ev: list(reviewer_teams))

    form = WriteTeamsMailForm.__new__(WriteTeamsMailForm)
    WriteTeamsMailForm.__init__(form)
    return form

def test_V2_304_BB_05_boundary_zero_reviewers_one_other(monkeypatch):
    o1 = SimpleNamespace(pk=10, name="O1")
    form = _init_form_bva(monkeypatch, reviewer_teams=[], other_teams=[o1])

    assert form.fields["recipients"].choices == [(10, "O1")]

def test_V2_304_BB_06_boundary_one_reviewer_zero_others(monkeypatch):
    r1 = SimpleNamespace(pk=1, name="R1")
    form = _init_form_bva(monkeypatch, reviewer_teams=[r1], other_teams=[])

    assert form.fields["recipients"].choices == [(1, "R1")]

def test_V2_304_BB_07_near_boundary_one_reviewer_one_other(monkeypatch):
    r1 = SimpleNamespace(pk=1, name="R1")
    o1 = SimpleNamespace(pk=10, name="O1")
    form = _init_form_bva(monkeypatch, reviewer_teams=[r1], other_teams=[o1])

    choices = form.fields["recipients"].choices
    assert len(choices) == 2
    assert str(choices[0][0]) == "Reviewers"
    assert choices[0][1] == [(1, "R1")]
    assert str(choices[1][0]) == "Other teams"
    assert choices[1][1] == [(10, "O1")]
```
