# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-397` (`is_speaker`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/rules.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_397_is_speaker.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số diễn giả (obj.speakers.all()) | Số lượng phần tử (bước nhảy 1) | 2 diễn giả | 0, 1, 2 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Người dùng (`user`), Đối tượng bài nộp (`obj`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Người dùng (user) | P1: ẩn danh (is_anonymous=True); P2: đã đăng nhập (is_anonymous=False) có pk khớp diễn giả; P3: đã đăng nhập (is_anonymous=False) có pk không khớp diễn giả nào | — |
| Đối tượng bài nộp (obj) | P1: None (hoặc obj.submission=None); P2: chưa lưu (_state.adding=True); P3: bài nộp đã lưu (_state.adding=False); P4: đối tượng bọc có .submission đã lưu | — |
| Số diễn giả (obj.speakers.all()) | P1: rỗng (0 diễn giả); P2: có ít nhất 1 diễn giả (>= 1) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-397-BB-01` | Phân hoạch | obj: P1; user: P2 | — | user(pk=1, is_anonymous=False), obj=None | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-397-BB-02` | Phân hoạch | obj: P2; user: P2 | obj._state.adding=True | user(pk=1, is_anonymous=False), obj chưa lưu | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-397-BB-03` | Phân hoạch | obj: P3; user: P1 | obj._state.adding=False, speakers=[user_id=1] | user(pk=1, is_anonymous=True), obj | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-397-BB-04` | Phân hoạch | obj: P3; user: P2 | obj._state.adding=False, speakers=[user_id=1, user_id=2] | user(pk=1, is_anonymous=False), obj | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-397-BB-05` | Phân hoạch | obj: P3; user: P3 | obj._state.adding=False, speakers=[user_id=2] | user(pk=1, is_anonymous=False), obj | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-397-BB-06` | Phân hoạch | obj: P4; user: P2 | wrapper.submission đã lưu, speakers=[user_id=7] | user(pk=7, is_anonymous=False), wrapper | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-397-BB-07` | Biên | len(obj.speakers.all()) = 0 (biên dưới vòng lặp) | user(pk=1, is_anonymous=False), obj._state.adding=False | speakers=[] | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-397-BB-08` | Cận biên | len(obj.speakers.all()) = 1 (min + 1, khớp) | user(pk=1, is_anonymous=False), obj._state.adding=False | speakers=[user_id=1] | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-397-BB-09` | Cận biên | len(obj.speakers.all()) = 2 (min + 2, khớp ở phần tử thứ 2) | user(pk=2, is_anonymous=False), obj._state.adding=False | speakers=[user_id=1, user_id=2] | True | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_397_is_speaker.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_397_is_speaker.py
"""V2-397 (is_speaker) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): obj
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): user
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from pretalx.submission.rules import is_speaker

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _make_submission(adding=False, speaker_user_ids=()):
    speakers = [SimpleNamespace(user_id=uid) for uid in speaker_user_ids]
    return SimpleNamespace(
        _state=SimpleNamespace(adding=adding),
        speakers=SimpleNamespace(all=lambda: speakers),
    )

def test_V2_397_BB_01_obj_none():
    user = SimpleNamespace(pk=1, is_anonymous=False)
    assert is_speaker(user, None) is False

def test_V2_397_BB_02_obj_adding_true():
    user = SimpleNamespace(pk=1, is_anonymous=False)
    obj = _make_submission(adding=True, speaker_user_ids=[1])
    assert is_speaker(user, obj) is False

def test_V2_397_BB_03_user_anonymous():
    user = SimpleNamespace(pk=1, is_anonymous=True)
    obj = _make_submission(adding=False, speaker_user_ids=[1])
    assert is_speaker(user, obj) is False

def test_V2_397_BB_04_user_is_speaker():
    user = SimpleNamespace(pk=1, is_anonymous=False)
    obj = _make_submission(adding=False, speaker_user_ids=[1, 2])
    assert is_speaker(user, obj) is True

def test_V2_397_BB_05_user_is_not_speaker():
    user = SimpleNamespace(pk=1, is_anonymous=False)
    obj = _make_submission(adding=False, speaker_user_ids=[2])
    assert is_speaker(user, obj) is False

def test_V2_397_BB_06_wrapper_with_submission_attribute():
    user = SimpleNamespace(pk=7, is_anonymous=False)
    sub = _make_submission(adding=False, speaker_user_ids=[7])
    wrapper = SimpleNamespace(submission=sub)
    assert is_speaker(user, wrapper) is True

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_submission_bva(speaker_user_ids):
    speakers = [SimpleNamespace(user_id=uid) for uid in speaker_user_ids]
    return SimpleNamespace(
        _state=SimpleNamespace(adding=False),
        speakers=SimpleNamespace(all=lambda: speakers),
    )

def test_V2_397_BB_07_boundary_zero_speakers():
    user = SimpleNamespace(pk=1, is_anonymous=False)
    obj = _make_submission_bva([])
    assert is_speaker(user, obj) is False

def test_V2_397_BB_08_near_boundary_one_speaker_matches():
    user = SimpleNamespace(pk=1, is_anonymous=False)
    obj = _make_submission_bva([1])
    assert is_speaker(user, obj) is True

def test_V2_397_BB_09_near_boundary_two_speakers_second_matches():
    user = SimpleNamespace(pk=2, is_anonymous=False)
    obj = _make_submission_bva([1, 2])
    assert is_speaker(user, obj) is True
```
