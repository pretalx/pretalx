# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-369` (`SpeakerProfile.get_instance_data`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/person/models/profile.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_369_SpeakerProfile_get_instance_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Trạng thái bản ghi mới (`self._state.adding`) | P1: `True` (chưa lưu DB) → không bổ sung data; P2: `False` (đã lưu DB) → bổ sung `name`, `email`, `user_email`, `profile_picture` | — (kiểu bool) |
| Tên hồ sơ diễn giả (`self.name`) | P1: chuỗi không rỗng (vd `"Alice"`); P2: chuỗi rỗng `""` hoặc `None` (dự phòng sang `self.user.name`) | — |
| Email hồ sơ diễn giả (`self.email`) | P1: có email (vd `"a@p.org"`); P2: `None` hoặc rỗng | — |
| Tài khoản liên kết (`self.user`) | P1: có đối tượng tài khoản (có `name` và `email`); P2: `None` | — |
| Mã ảnh đại diện (`self.profile_picture_id`) | P1: có mã ảnh hợp lệ (vd `5`); P2: `None` | — |
| Tệp ảnh đại diện (`self.profile_picture.avatar`) | P1: có tệp ảnh truthy (có thuộc tính `.name`); P2: `None` hoặc falsy | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-369-BB-01` | Phân hoạch | _state.adding: P1 | super().get_instance_data() trả về {"code": "ABC", "invitation_token": "tok"} | adding=True | {"code": "ABC"} (đã xóa "invitation_token", không thêm name/user_email/profile_picture) | Đúng như kết quả mong đợi | **Pass** |
| `V2-369-BB-02` | Phân hoạch | _state.adding: P2; self.name: P1; self.email: P1; self.user: P1; profile_picture_id: P1; avatar: P1 | super().get_instance_data() trả về {"code": "ABC", "invitation_token": "tok"} | adding=False, name="Alice", email="a@p.org", user=(name="U", email="u@p.org"), profile_picture_id=5, avatar.name="av.png" | {"code": "ABC", "name": "Alice", "email": "a@p.org", "user_email": "u@p.org", "profile_picture": "av.png"} | Đúng như kết quả mong đợi | **Pass** |
| `V2-369-BB-03` | Phân hoạch | _state.adding: P2; self.name: P2; self.email: P1; self.user: P1; profile_picture_id: P2 (None) | super().get_instance_data() trả về {"code": "XYZ"} | adding=False, name="", email="e@p.org", user=(name="Bob", email="b@p.org"), profile_picture_id=None | {"code": "XYZ", "name": "Bob", "email": "e@p.org", "user_email": "b@p.org", "profile_picture": None} | Đúng như kết quả mong đợi | **Pass** |
| `V2-369-BB-04` | Phân hoạch | _state.adding: P2; self.name: P2; self.email: P2 (None); self.user: P2 (None); profile_picture_id: P1; avatar: P2 (None) | super().get_instance_data() trả về {"code": "QWE"} | adding=False, name=None, email=None, user=None, profile_picture_id=3, avatar=None | {"code": "QWE", "name": None, "email": None, "user_email": None, "profile_picture": None} | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_369_SpeakerProfile_get_instance_data.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_369_SpeakerProfile_get_instance_data.py
"""V2-369 (SpeakerProfile.get_instance_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương:
    * Trạng thái bản ghi mới (self._state.adding)
    * Tên hồ sơ diễn giả (self.name)
    * Email hồ sơ diễn giả (self.email)
    * Tài khoản liên kết (self.user)
    * Mã ảnh đại diện (self.profile_picture_id)
    * Tệp ảnh đại diện (self.profile_picture.avatar)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.person.models.profile import SpeakerProfile

_PARENT_CLS = next(
    c for c in SpeakerProfile.__mro__ if "get_instance_data" in c.__dict__ and c is not SpeakerProfile
)

def _make_profile(monkeypatch, *, adding, name=None, email=None, user=None, profile_picture_id=None, profile_picture=None):
    monkeypatch.setattr(SpeakerProfile, "user", user)
    monkeypatch.setattr(SpeakerProfile, "profile_picture", profile_picture)
    obj = object.__new__(SpeakerProfile)
    obj._state = SimpleNamespace(adding=adding, fields_cache={})
    obj.name = name
    obj.email = email
    obj.profile_picture_id = profile_picture_id
    return obj

def test_V2_369_BB_01_adding_true_returns_super_without_token(monkeypatch):
    monkeypatch.setattr(
        _PARENT_CLS,
        "get_instance_data",
        lambda self: {"code": "ABC", "invitation_token": "tok"},
    )
    profile = _make_profile(monkeypatch, adding=True)

    result = profile.get_instance_data()

    assert result == {"code": "ABC"}

def test_V2_369_BB_02_adding_false_with_name_user_and_avatar(monkeypatch):
    monkeypatch.setattr(
        _PARENT_CLS,
        "get_instance_data",
        lambda self: {"code": "ABC", "invitation_token": "tok"},
    )
    profile = _make_profile(
        monkeypatch,
        adding=False,
        name="Alice",
        email="a@p.org",
        user=SimpleNamespace(name="U", email="u@p.org"),
        profile_picture_id=5,
        profile_picture=SimpleNamespace(avatar=SimpleNamespace(name="av.png")),
    )

    result = profile.get_instance_data()

    assert result == {
        "code": "ABC",
        "name": "Alice",
        "email": "a@p.org",
        "user_email": "u@p.org",
        "profile_picture": "av.png",
    }

def test_V2_369_BB_03_adding_false_fallback_user_name_and_no_picture_id(monkeypatch):
    monkeypatch.setattr(
        _PARENT_CLS,
        "get_instance_data",
        lambda self: {"code": "XYZ"},
    )
    profile = _make_profile(
        monkeypatch,
        adding=False,
        name="",
        email="e@p.org",
        user=SimpleNamespace(name="Bob", email="b@p.org"),
        profile_picture_id=None,
        profile_picture=None,
    )

    result = profile.get_instance_data()

    assert result == {
        "code": "XYZ",
        "name": "Bob",
        "email": "e@p.org",
        "user_email": "b@p.org",
        "profile_picture": None,
    }

def test_V2_369_BB_04_adding_false_no_user_and_empty_avatar(monkeypatch):
    monkeypatch.setattr(
        _PARENT_CLS,
        "get_instance_data",
        lambda self: {"code": "QWE"},
    )
    profile = _make_profile(
        monkeypatch,
        adding=False,
        name=None,
        email=None,
        user=None,
        profile_picture_id=3,
        profile_picture=SimpleNamespace(avatar=None),
    )

    result = profile.get_instance_data()

    assert result == {
        "code": "QWE",
        "name": None,
        "email": None,
        "user_email": None,
        "profile_picture": None,
    }
```
