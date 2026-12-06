# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-189` (`UserEventPreferences.clear`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/person/models/preferences.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_189_UserEventPreferences_clear.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Path (trạng thái (parent, key) từ self._retrieve_parent(path, create=False)) | P1: parent là dict chứa key → xóa key khỏi parent; P2: parent là dict không chứa key → giữ nguyên parent | P3: parent không phải dict (None / giá trị vô hướng) → bỏ qua âm thầm |
| Commit | P1: False (mặc định) → không gọi self.save(); P2: True → gọi self.save() | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-189-BB-01` | Phân hoạch | path: P1; commit: P1 | parent = {"theme": "dark", "lang": "en"}, _retrieve_parent trả về (parent, "theme") | clear("ui.theme", commit=False) | "theme" bị xóa khỏi parent, "lang" giữ nguyên, không gọi save(), trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-189-BB-02` | Phân hoạch | path: P1; commit: P2 | parent = {"theme": "dark"}, _retrieve_parent trả về (parent, "theme") | clear("ui.theme", commit=True) | "theme" bị xóa khỏi parent, gọi save() đúng 1 lần, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-189-BB-03` | Phân hoạch | path: P2; commit: P1 | parent = {"lang": "en"}, _retrieve_parent trả về (parent, "missing") | clear("ui.missing") | parent giữ nguyên {"lang": "en"}, không gọi save(), trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-189-BB-04` | Phân hoạch | path: P3; commit: P1 | _retrieve_parent trả về (None, "x") | clear("invalid.path.x", commit=False) | Không ném lỗi, không gọi save(), trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-189-BB-05` | Phân hoạch | path: P3; commit: P2 | _retrieve_parent trả về ("not-a-dict", "x") | clear("scalar.x", commit=True) | Không ném lỗi, gọi save() đúng 1 lần, trả về None | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_189_UserEventPreferences_clear.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_189_UserEventPreferences_clear.py
"""V2-189 (UserEventPreferences.clear) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): path (trạng thái (parent, key) từ self._retrieve_parent(path, create=False)), commit
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from pretalx.person.models.preferences import UserEventPreferences

def _prefs(parent, key):
    retrieve = MagicMock(return_value=(parent, key))
    save = MagicMock()
    return SimpleNamespace(_retrieve_parent=retrieve, save=save)

def test_V2_189_BB_01_existing_key_without_commit():
    parent = {"theme": "dark", "lang": "en"}
    prefs = _prefs(parent, "theme")

    result = UserEventPreferences.clear(prefs, "ui.theme", commit=False)

    assert result is None
    assert parent == {"lang": "en"}
    prefs._retrieve_parent.assert_called_once_with("ui.theme", create=False)
    prefs.save.assert_not_called()

def test_V2_189_BB_02_existing_key_with_commit():
    parent = {"theme": "dark"}
    prefs = _prefs(parent, "theme")

    result = UserEventPreferences.clear(prefs, "ui.theme", commit=True)

    assert result is None
    assert parent == {}
    prefs.save.assert_called_once_with()

def test_V2_189_BB_03_missing_key_in_dict_silent():
    parent = {"lang": "en"}
    prefs = _prefs(parent, "missing")

    result = UserEventPreferences.clear(prefs, "ui.missing")

    assert result is None
    assert parent == {"lang": "en"}
    prefs.save.assert_not_called()

def test_V2_189_BB_04_none_parent_without_commit():
    prefs = _prefs(None, "x")

    result = UserEventPreferences.clear(prefs, "invalid.path.x", commit=False)

    assert result is None
    prefs.save.assert_not_called()

def test_V2_189_BB_05_non_dict_parent_with_commit():
    prefs = _prefs("not-a-dict", "x")

    result = UserEventPreferences.clear(prefs, "scalar.x", commit=True)

    assert result is None
    prefs.save.assert_called_once_with()
```
