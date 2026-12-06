# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-122` (`adopt_profile_picture`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/person/domain/profile.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_122_adopt_profile_picture.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Profile.profile_picture | P1: None (falsy) → thoát sớm; P2: ảnh có user_id is None → gán picture.user = user và lưu; P3: ảnh có user_id khác None → giữ nguyên chủ ảnh | — |
| User.profile_picture_id | P1: None / falsy → gán user.profile_picture = picture và lưu; P2: khác None / truthy → không ghi đè ảnh đại diện của user | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-122-BB-01` | Phân hoạch | profile.profile_picture: P1; user.profile_picture_id: P1 | profile.profile_picture = None | adopt_profile_picture(profile, user) | Trả về None, không gọi user.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-122-BB-02` | Phân hoạch | profile.profile_picture: P2; user.profile_picture_id: P1 | picture.user_id = None, user.profile_picture_id = None | adopt_profile_picture(profile, user) | Gán picture.user = user, gọi picture.save(update_fields=['user']); gán user.profile_picture = picture, gọi user.save(update_fields=['profile_picture']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-122-BB-03` | Phân hoạch | profile.profile_picture: P2; user.profile_picture_id: P2 | picture.user_id = None, user.profile_picture_id = 99 | adopt_profile_picture(profile, user) | Gán picture.user = user, gọi picture.save(update_fields=['user']); không gọi user.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-122-BB-04` | Phân hoạch | profile.profile_picture: P3; user.profile_picture_id: P1 | picture.user_id = 7, user.profile_picture_id = None | adopt_profile_picture(profile, user) | Không gọi picture.save(); gán user.profile_picture = picture, gọi user.save(update_fields=['profile_picture']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-122-BB-05` | Phân hoạch | profile.profile_picture: P3; user.profile_picture_id: P2 | picture.user_id = 7, user.profile_picture_id = 99 | adopt_profile_picture(profile, user) | Không gọi picture.save() và không gọi user.save() | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_122_adopt_profile_picture.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_122_adopt_profile_picture.py
"""V2-122 (adopt_profile_picture) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): profile.profile_picture, user.profile_picture_id
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.person.domain.profile import adopt_profile_picture

pytestmark = pytest.mark.unit

def _make_picture(user_id=None):
    return SimpleNamespace(user_id=user_id, user=None, save=MagicMock())

def _make_user(profile_picture_id=None):
    return SimpleNamespace(
        profile_picture_id=profile_picture_id,
        profile_picture=None,
        save=MagicMock(),
    )

def test_V2_122_BB_01():
    profile = SimpleNamespace(profile_picture=None)
    user = _make_user(profile_picture_id=None)
    assert adopt_profile_picture(profile, user) is None
    user.save.assert_not_called()

def test_V2_122_BB_02():
    picture = _make_picture(user_id=None)
    profile = SimpleNamespace(profile_picture=picture)
    user = _make_user(profile_picture_id=None)

    assert adopt_profile_picture(profile, user) is None
    assert picture.user is user
    picture.save.assert_called_once_with(update_fields=["user"])
    assert user.profile_picture is picture
    user.save.assert_called_once_with(update_fields=["profile_picture"])

def test_V2_122_BB_03():
    picture = _make_picture(user_id=None)
    profile = SimpleNamespace(profile_picture=picture)
    user = _make_user(profile_picture_id=99)

    adopt_profile_picture(profile, user)
    assert picture.user is user
    picture.save.assert_called_once_with(update_fields=["user"])
    user.save.assert_not_called()

def test_V2_122_BB_04():
    picture = _make_picture(user_id=7)
    profile = SimpleNamespace(profile_picture=picture)
    user = _make_user(profile_picture_id=None)

    adopt_profile_picture(profile, user)
    picture.save.assert_not_called()
    assert user.profile_picture is picture
    user.save.assert_called_once_with(update_fields=["profile_picture"])

def test_V2_122_BB_05():
    picture = _make_picture(user_id=7)
    profile = SimpleNamespace(profile_picture=picture)
    user = _make_user(profile_picture_id=99)

    adopt_profile_picture(profile, user)
    picture.save.assert_not_called()
    user.save.assert_not_called()
```
