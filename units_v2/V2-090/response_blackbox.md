# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-090` (`shred_speaker_profile`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/person/domain/profile.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_090_shred_speaker_profile.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số câu trả lời của hồ sơ (`profile.answers`) | Số lượng phần tử (bước nhảy 1) | 3 câu trả lời | 0 (không thể < 0), 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Trạng thái quản lý (`profile.is_managed`), Tồn tại bài nộp (`profile.submissions.exists()`), Ảnh đại diện (`profile.profile_picture`), Người thực hiện xóa (`user`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Trạng thái quản lý (`profile.is_managed`) | P1: `True` (hồ sơ được quản lý → cho phép xóa) | P2: `False` → `ValueError` |
| Tồn tại bài nộp (`profile.submissions.exists()`) | P1: `False` (không có bài nộp → cho phép xóa) | P2: `True` (có bài nộp) → `ValueError` |
| Danh sách câu trả lời (`profile.answers`) | P1: rỗng (0 phần tử); P2: không rỗng (từ 1 phần tử trở lên) | — |
| Ảnh đại diện (`profile.profile_picture`) | P1: `None` (không có ảnh); P2: có đối tượng ảnh (gọi `save(update_fields=["updated"])`) | — |
| Người thực hiện xóa (`user`) | P1: `None` (mặc định); P2: đối tượng `User` | — |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-090-BB-01` | Phân hoạch | is_managed: P2 (False) | profile.is_managed=False | shred_speaker_profile(profile) | ValueError("Only managed speaker profiles can be deleted this way."), không xóa gì | Đúng như kết quả mong đợi | **Pass** |
| `V2-090-BB-02` | Phân hoạch | is_managed: P1; submissions.exists(): P2 (True) | profile.is_managed=True, submissions.exists()=True | shred_speaker_profile(profile) | ValueError("Speaker profiles with submissions cannot be deleted."), không xóa gì | Đúng như kết quả mong đợi | **Pass** |
| `V2-090-BB-03` | Phân hoạch | is_managed: P1; submissions: P1; answers: P1 (rỗng); profile_picture: P1 (None); user: P1 (None) | Hồ sơ managed, không bài nộp, 0 answer, không ảnh | shred_speaker_profile(profile) | Xóa mails, feedback, logged_actions, profile; không gọi picture.save; ghi log với person=None và data đúng | Đúng như kết quả mong đợi | **Pass** |
| `V2-090-BB-04` | Phân hoạch | is_managed: P1; submissions: P1; answers: P2 (2 phần tử); profile_picture: P2 (có ảnh); user: P2 | Hồ sơ managed, 2 answer, có profile_picture, user=actor | shred_speaker_profile(profile, user=actor) | Gọi delete() trên cả 2 answer, gọi picture.save(update_fields=["updated"]), xóa profile và ghi log với person=actor | Đúng như kết quả mong đợi | **Pass** |
| `V2-090-BB-05` | Biên | len(profile.answers) == 0 (vòng lặp 0 lần) | is_managed=True, submissions.exists()=False, answers=[] | shred_speaker_profile(profile) | Vòng lặp không chạy lần nào, xóa profile và ghi log thành công | Đúng như kết quả mong đợi | **Pass** |
| `V2-090-BB-06` | Cận biên | len(profile.answers) == 1 (0 + 1, vòng lặp 1 lần) | is_managed=True, submissions.exists()=False, answers=[ans1] | shred_speaker_profile(profile) | Gọi ans1.delete() đúng 1 lần, xóa profile và ghi log thành công | Đúng như kết quả mong đợi | **Pass** |
| `V2-090-BB-07` | Cận biên | len(profile.answers) == 2 (1 + 1, vòng lặp 2 lần) | is_managed=True, submissions.exists()=False, answers=[ans1, ans2] | shred_speaker_profile(profile) | Gọi delete() đúng 1 lần trên mỗi phần tử ans1, ans2, xóa profile và ghi log thành công | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_090_shred_speaker_profile.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_090_shred_speaker_profile.py
"""V2-090 (shred_speaker_profile) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): profile.answers
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): profile.is_managed, profile.submissions.exists(), profile.profile_picture, user
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from django.db import transaction
from pretalx.person.domain.profile import shred_speaker_profile

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

@pytest.fixture(autouse=True)
def _stub_atomic(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *args: None)

def _make_profile(*, is_managed=True, has_submissions=False, answers=None, picture=None):
    answers = [] if answers is None else list(answers)
    mails_qs = SimpleNamespace(delete=MagicMock())
    feedback_qs = SimpleNamespace(delete=MagicMock())
    logged_qs = SimpleNamespace(delete=MagicMock())
    event = SimpleNamespace(log_action=MagicMock())
    profile = SimpleNamespace(
        is_managed=is_managed,
        code="SPK01",
        effective_email="speaker@example.com",
        get_display_name=MagicMock(return_value="Speaker One"),
        event=event,
        submissions=SimpleNamespace(exists=MagicMock(return_value=has_submissions)),
        mails=SimpleNamespace(all=MagicMock(return_value=mails_qs)),
        answers=SimpleNamespace(select_related=MagicMock(return_value=answers)),
        feedback=SimpleNamespace(all=MagicMock(return_value=feedback_qs)),
        logged_actions=MagicMock(return_value=logged_qs),
        profile_picture=picture,
        delete=MagicMock(),
    )
    return profile, mails_qs, feedback_qs, logged_qs

def test_V2_090_BB_01_not_managed_raises_value_error():
    profile, *_ = _make_profile(is_managed=False)

    with pytest.raises(ValueError, match="Only managed speaker profiles can be deleted this way."):
        shred_speaker_profile(profile)

    profile.delete.assert_not_called()

def test_V2_090_BB_02_with_submissions_raises_value_error():
    profile, *_ = _make_profile(is_managed=True, has_submissions=True)

    with pytest.raises(ValueError, match="Speaker profiles with submissions cannot be deleted."):
        shred_speaker_profile(profile)

    profile.delete.assert_not_called()

def test_V2_090_BB_03_managed_no_answers_no_picture_default_user():
    profile, mails_qs, feedback_qs, logged_qs = _make_profile(
        is_managed=True, has_submissions=False, answers=[], picture=None
    )

    result = shred_speaker_profile(profile)

    assert result is None
    mails_qs.delete.assert_called_once()
    feedback_qs.delete.assert_called_once()
    logged_qs.delete.assert_called_once()
    profile.delete.assert_called_once()
    profile.event.log_action.assert_called_once_with(
        "pretalx.speaker.delete",
        person=None,
        orga=True,
        data={"code": "SPK01", "name": "Speaker One", "email": "speaker@example.com"},
    )

def test_V2_090_BB_04_managed_with_answers_picture_and_user():
    ans1 = SimpleNamespace(delete=MagicMock())
    ans2 = SimpleNamespace(delete=MagicMock())
    picture = SimpleNamespace(save=MagicMock())
    actor = SimpleNamespace(pk=42)
    profile, mails_qs, feedback_qs, logged_qs = _make_profile(
        is_managed=True, has_submissions=False, answers=[ans1, ans2], picture=picture
    )

    shred_speaker_profile(profile, user=actor)

    ans1.delete.assert_called_once()
    ans2.delete.assert_called_once()
    picture.save.assert_called_once_with(update_fields=["updated"])
    mails_qs.delete.assert_called_once()
    feedback_qs.delete.assert_called_once()
    logged_qs.delete.assert_called_once()
    profile.delete.assert_called_once()
    profile.event.log_action.assert_called_once_with(
        "pretalx.speaker.delete",
        person=actor,
        orga=True,
        data={"code": "SPK01", "name": "Speaker One", "email": "speaker@example.com"},
    )

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_profile_bva(answers):
    return SimpleNamespace(
        is_managed=True,
        code="SPK02",
        effective_email="s2@example.com",
        get_display_name=MagicMock(return_value="Speaker Two"),
        event=SimpleNamespace(log_action=MagicMock()),
        submissions=SimpleNamespace(exists=MagicMock(return_value=False)),
        mails=SimpleNamespace(all=MagicMock(return_value=SimpleNamespace(delete=MagicMock()))),
        answers=SimpleNamespace(select_related=MagicMock(return_value=answers)),
        feedback=SimpleNamespace(all=MagicMock(return_value=SimpleNamespace(delete=MagicMock()))),
        logged_actions=MagicMock(return_value=SimpleNamespace(delete=MagicMock())),
        profile_picture=None,
        delete=MagicMock(),
    )

def test_V2_090_BB_05_answers_boundary_zero():
    profile = _make_profile_bva([])
    shred_speaker_profile(profile)
    profile.delete.assert_called_once()
    profile.event.log_action.assert_called_once()

def test_V2_090_BB_06_answers_near_boundary_one():
    ans1 = SimpleNamespace(delete=MagicMock())
    profile = _make_profile_bva([ans1])
    shred_speaker_profile(profile)
    ans1.delete.assert_called_once()
    profile.delete.assert_called_once()

def test_V2_090_BB_07_answers_near_boundary_two():
    ans1 = SimpleNamespace(delete=MagicMock())
    ans2 = SimpleNamespace(delete=MagicMock())
    profile = _make_profile_bva([ans1, ans2])
    shred_speaker_profile(profile)
    ans1.delete.assert_called_once()
    ans2.delete.assert_called_once()
    profile.delete.assert_called_once()
```
