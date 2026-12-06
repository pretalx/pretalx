# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-394` (`Submission.does_accept_feedback`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/models/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_394_Submission_does_accept_feedback.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Thời điểm bắt đầu (self.slot.start) | Ngày giờ (bước nhảy 1 giây) | 2026-06-01 10:00:00 | 2026-06-01 11:59:59 (now - 1 giây), 2026-06-01 12:00:00 (now), 2026-06-01 12:00:01 (now + 1 giây) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Lịch chiếu (`self.slot`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Lịch chiếu (self.slot) | P1: None (chưa xếp lịch); P2: có đối tượng lịch chiếu | — |
| Thời điểm bắt đầu (self.slot.start) | P1: None; P2: trước thời điểm hiện tại (< now); P3: từ thời điểm hiện tại trở đi (>= now) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-394-BB-01` | Phân hoạch | slot: P1 | now() = 2026-06-01 12:00:00 | slot=None | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-394-BB-02` | Phân hoạch | slot: P2; slot.start: P1 | now() = 2026-06-01 12:00:00 | slot.start=None | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-394-BB-03` | Phân hoạch | slot: P2; slot.start: P2 | now() = 2026-06-01 12:00:00 | slot.start=2026-06-01 10:00:00 | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-394-BB-04` | Phân hoạch | slot: P2; slot.start: P3 | now() = 2026-06-01 12:00:00 | slot.start=2026-06-01 14:00:00 | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-394-BB-05` | Biên | slot.start == now() (2026-06-01 12:00:00) | now() = 2026-06-01 12:00:00 | slot.start=2026-06-01 12:00:00 | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-394-BB-06` | Cận biên | slot.start = now() - 1 giây (2026-06-01 11:59:59) | now() = 2026-06-01 12:00:00 | slot.start=2026-06-01 11:59:59 | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-394-BB-07` | Cận biên | slot.start = now() + 1 giây (2026-06-01 12:00:01) | now() = 2026-06-01 12:00:00 | slot.start=2026-06-01 12:00:01 | False | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_394_Submission_does_accept_feedback.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_394_Submission_does_accept_feedback.py
"""V2-394 (Submission.does_accept_feedback) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.slot.start
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.slot
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from datetime import datetime, timezone
from types import SimpleNamespace
from pretalx.submission.models import submission as submission_mod
from pretalx.submission.models.submission import Submission

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

FIXED_NOW = datetime(2026, 6, 1, 12, 0, 0, tzinfo=timezone.utc)

def test_V2_394_BB_01_slot_is_none(monkeypatch):
    monkeypatch.setattr(submission_mod, "now", lambda: FIXED_NOW)
    sub = SimpleNamespace(slot=None)
    assert Submission.does_accept_feedback.func(sub) is False

def test_V2_394_BB_02_slot_start_is_none(monkeypatch):
    monkeypatch.setattr(submission_mod, "now", lambda: FIXED_NOW)
    sub = SimpleNamespace(slot=SimpleNamespace(start=None))
    assert Submission.does_accept_feedback.func(sub) is False

def test_V2_394_BB_03_slot_start_in_past(monkeypatch):
    monkeypatch.setattr(submission_mod, "now", lambda: FIXED_NOW)
    sub = SimpleNamespace(
        slot=SimpleNamespace(start=datetime(2026, 6, 1, 10, 0, 0, tzinfo=timezone.utc))
    )
    assert Submission.does_accept_feedback.func(sub) is True

def test_V2_394_BB_04_slot_start_in_future(monkeypatch):
    monkeypatch.setattr(submission_mod, "now", lambda: FIXED_NOW)
    sub = SimpleNamespace(
        slot=SimpleNamespace(start=datetime(2026, 6, 1, 14, 0, 0, tzinfo=timezone.utc))
    )
    assert Submission.does_accept_feedback.func(sub) is False

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_394_BB_05_boundary_start_equals_now(monkeypatch):
    monkeypatch.setattr(submission_mod, "now", lambda: FIXED_NOW)
    sub = SimpleNamespace(slot=SimpleNamespace(start=FIXED_NOW))
    assert Submission.does_accept_feedback.func(sub) is False

def test_V2_394_BB_06_near_boundary_start_minus_1_second(monkeypatch):
    monkeypatch.setattr(submission_mod, "now", lambda: FIXED_NOW)
    sub = SimpleNamespace(
        slot=SimpleNamespace(start=datetime(2026, 6, 1, 11, 59, 59, tzinfo=timezone.utc))
    )
    assert Submission.does_accept_feedback.func(sub) is True

def test_V2_394_BB_07_near_boundary_start_plus_1_second(monkeypatch):
    monkeypatch.setattr(submission_mod, "now", lambda: FIXED_NOW)
    sub = SimpleNamespace(
        slot=SimpleNamespace(start=datetime(2026, 6, 1, 12, 0, 1, tzinfo=timezone.utc))
    )
    assert Submission.does_accept_feedback.func(sub) is False
```
