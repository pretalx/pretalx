# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-064` (`SubmissionTable.__init__`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/tables/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_064_SubmissionTable___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm chỉ có các biến Bật/Tắt hoặc trạng thái rời rạc, không có biến mang biên số.

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Không có biến mang biên số | — | — | Chỉ áp dụng phân hoạch ở Mục 2 |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào**. Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Quyền xem diễn giả (can_view_speakers) | P1: None (lấy từ quyền sự kiện); P2: True; P3: False | — |
| Quyền cập nhật bài nộp (has_update_permission) | P1: True; P2: False | — |
| Sự kiện hiện tại (self.event) | P1: có đối tượng sự kiện; P2: None (không có sự kiện) | — |
| Cờ tính năng đăng ký tham dự (attendee_signup) | P1: True (bật); P2: False (tắt) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-064-BB-01` | Phân hoạch | can_view_speakers: P2; has_update_permission: P1; self.event: P1; attendee_signup: P1 | exclude=[] | can_view_speakers=True | self.can_view_speakers=True; self.exclude=[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-064-BB-02` | Phân hoạch | can_view_speakers: P3; has_update_permission: P1; self.event: P1; attendee_signup: P1 | exclude=[] | can_view_speakers=False | self.can_view_speakers=False; self.exclude=['speakers', 'speaker_ids', 'speaker_emails'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-064-BB-03` | Phân hoạch | can_view_speakers: P2; has_update_permission: P2; self.event: P1; attendee_signup: P1 | exclude=[] | can_view_speakers=True | self.exclude=['is_featured', 'actions', 'internal_notes', 'speaker_emails'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-064-BB-04` | Phân hoạch | can_view_speakers: P1 (perm=True); has_update_permission: P1; self.event: P1; attendee_signup: P2 | has_event_permission→True, exclude=['base'] | can_view_speakers=None | self.can_view_speakers=True; self.exclude=['base', 'requires_signup', 'attendee_signup_count'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-064-BB-05` | Phân hoạch | can_view_speakers: P1 (perm=False); has_update_permission: P2; self.event: P2 (None) | has_event_permission→False, exclude=[] | can_view_speakers=None | self.can_view_speakers=False; self.exclude chứa đủ 8 cột bị loại trừ | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_064_SubmissionTable___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_064_SubmissionTable___init.py
"""V2-064 (SubmissionTable.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): can_view_speakers, self.has_update_permission, self.event, cờ tính năng attendee_signup
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.orga.tables.submission import SubmissionTable

pytestmark = pytest.mark.unit

def _make_table(
    monkeypatch,
    *,
    can_view_speakers=None,
    has_speaker_perm=True,
    has_update_permission=True,
    event=None,
    initial_exclude=(),
):
    def fake_super_init(self, *args, **kwargs):
        self.exclude = tuple(initial_exclude)
        self.has_update_permission = has_update_permission
        self.event = event
        self.has_event_permission = lambda perm: has_speaker_perm

    monkeypatch.setattr(
        SubmissionTable.__bases__[0], "__init__", fake_super_init, raising=False
    )
    return SubmissionTable(can_view_speakers=can_view_speakers)

def _event_with_signup(enabled: bool):
    return SimpleNamespace(get_feature_flag=lambda name: enabled if name == "attendee_signup" else False)

def test_v2_064_bb_01_all_permissions_and_signup_enabled(monkeypatch):
    table = _make_table(
        monkeypatch,
        can_view_speakers=True,
        has_update_permission=True,
        event=_event_with_signup(True),
    )
    assert table.can_view_speakers is True
    assert table.exclude == []

def test_v2_064_bb_02_cannot_view_speakers(monkeypatch):
    table = _make_table(
        monkeypatch,
        can_view_speakers=False,
        has_update_permission=True,
        event=_event_with_signup(True),
    )
    assert table.can_view_speakers is False
    assert table.exclude == ["speakers", "speaker_ids", "speaker_emails"]

def test_v2_064_bb_03_no_update_permission(monkeypatch):
    table = _make_table(
        monkeypatch,
        can_view_speakers=True,
        has_update_permission=False,
        event=_event_with_signup(True),
    )
    assert table.exclude == [
        "is_featured",
        "actions",
        "internal_notes",
        "speaker_emails",
    ]

def test_v2_064_bb_04_none_can_view_speakers_and_signup_disabled(monkeypatch):
    table = _make_table(
        monkeypatch,
        can_view_speakers=None,
        has_speaker_perm=True,
        has_update_permission=True,
        event=_event_with_signup(False),
        initial_exclude=("base",),
    )
    assert table.can_view_speakers is True
    assert table.exclude == ["base", "requires_signup", "attendee_signup_count"]

def test_v2_064_bb_05_no_permissions_and_no_event(monkeypatch):
    table = _make_table(
        monkeypatch,
        can_view_speakers=None,
        has_speaker_perm=False,
        has_update_permission=False,
        event=None,
    )
    assert table.can_view_speakers is False
    assert table.exclude == [
        "speakers",
        "speaker_ids",
        "is_featured",
        "actions",
        "internal_notes",
        "speaker_emails",
        "requires_signup",
        "attendee_signup_count",
    ]
```
