# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-371` (`User.delete_files`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/person/models/user.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_371_User_delete_files.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Danh sách ảnh của người dùng (`self.pictures.all()`) | Số lượng phần tử (bước nhảy 1) | 3 ảnh | 0 ảnh (không thể < 0), 1 ảnh, 2 ảnh |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách ảnh của người dùng (`self.pictures.all()`) | P1: danh sách rỗng (0 ảnh) → không xóa ảnh nào, gọi `super().delete_files()`; P2: danh sách có ≥ 1 ảnh → gọi `delete()` trên từng ảnh rồi gọi `super().delete_files()` | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-371-BB-01` | Phân hoạch | self.pictures.all(): P1 | super().delete_files được stub trả về "done" | self.pictures.all() trả về [] | Không có ảnh nào bị xóa; gọi super().delete_files() và trả về "done" | Đúng như kết quả mong đợi | **Pass** |
| `V2-371-BB-02` | Phân hoạch | self.pictures.all(): P2 | super().delete_files được stub trả về "done" | self.pictures.all() trả về [pic1, pic2] | pic1.delete() và pic2.delete() đều được gọi 1 lần; gọi super().delete_files() và trả về "done" | Đúng như kết quả mong đợi | **Pass** |
| `V2-371-BB-03` | Biên | số ảnh = 0 (không thể < 0) | super().delete_files được stub trả về True | self.pictures.all() == [] | Vòng lặp không chạy, trả về True | Đúng như kết quả mong đợi | **Pass** |
| `V2-371-BB-04` | Cận biên | số ảnh = 1 (vòng lặp 1 lần) | super().delete_files được stub trả về True | self.pictures.all() == [pic1] | pic1.delete() gọi 1 lần, trả về True | Đúng như kết quả mong đợi | **Pass** |
| `V2-371-BB-05` | Cận biên | số ảnh = 2 (vòng lặp 2 lần) | super().delete_files được stub trả về True | self.pictures.all() == [pic1, pic2] | pic1.delete() và pic2.delete() mỗi hàm gọi 1 lần, trả về True | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_371_User_delete_files.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_371_User_delete_files.py
"""V2-371 (User.delete_files) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh (OFAT):
    * Danh sách ảnh của người dùng (self.pictures.all()): Số lượng phần tử (ε = 1), nom = 3 ảnh, biên = 0 (không thể < 0), 1, 2
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
from pretalx.person.models.user import User

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

_PARENT_DELETE_CLS = next(
    c for c in User.__mro__ if "delete_files" in c.__dict__ and c is not User
)

def _setup_user(monkeypatch, pictures, super_return="done"):
    super_mock = MagicMock(return_value=super_return)
    monkeypatch.setattr(_PARENT_DELETE_CLS, "delete_files", super_mock)
    monkeypatch.setattr(User, "pictures", SimpleNamespace(all=lambda: pictures))
    u = object.__new__(User)
    return u, super_mock

def test_V2_371_BB_01_no_pictures_calls_super_only(monkeypatch):
    u, super_mock = _setup_user(monkeypatch, [], super_return="done")

    result = u.delete_files()

    assert result == "done"
    super_mock.assert_called_once_with()

def test_V2_371_BB_02_multiple_pictures_deletes_all_and_calls_super(monkeypatch):
    pic1 = SimpleNamespace(delete=MagicMock())
    pic2 = SimpleNamespace(delete=MagicMock())
    u, super_mock = _setup_user(monkeypatch, [pic1, pic2], super_return="done")

    result = u.delete_files()

    pic1.delete.assert_called_once_with()
    pic2.delete.assert_called_once_with()
    assert result == "done"
    super_mock.assert_called_once_with()

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _setup_user_bva(monkeypatch, pictures):
    super_mock = MagicMock(return_value=True)
    monkeypatch.setattr(_PARENT_DELETE_CLS, "delete_files", super_mock)
    monkeypatch.setattr(User, "pictures", SimpleNamespace(all=lambda: pictures))
    return object.__new__(User), super_mock

def test_V2_371_BB_03_boundary_0_pictures(monkeypatch):
    u, super_mock = _setup_user_bva(monkeypatch, [])
    assert u.delete_files() is True
    super_mock.assert_called_once_with()

def test_V2_371_BB_04_near_boundary_1_picture(monkeypatch):
    pic1 = SimpleNamespace(delete=MagicMock())
    u, super_mock = _setup_user_bva(monkeypatch, [pic1])
    assert u.delete_files() is True
    pic1.delete.assert_called_once_with()
    super_mock.assert_called_once_with()

def test_V2_371_BB_05_near_boundary_2_pictures(monkeypatch):
    pic1 = SimpleNamespace(delete=MagicMock())
    pic2 = SimpleNamespace(delete=MagicMock())
    u, super_mock = _setup_user_bva(monkeypatch, [pic1, pic2])
    assert u.delete_files() is True
    pic1.delete.assert_called_once_with()
    pic2.delete.assert_called_once_with()
    super_mock.assert_called_once_with()
```
