# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-132` (`PretalxSerializer.get_with_fallback`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/api/serializers/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_132_PretalxSerializer_get_with_fallback.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Từ điển dữ liệu cập nhật (data) | P1: chứa khóa với giá trị khác rỗng; P2: chứa khóa với giá trị rỗng hoặc giả (None, '', 0); P3: không chứa khóa | Không áp dụng |
| Tên khóa cần lấy (key) | P1: tên trường tồn tại trong data hoặc instance; P2: tên trường không tồn tại trong cả hai | Không áp dụng |
| Đối tượng gốc (self.instance) | P1: khác None và có thuộc tính tương ứng; P2: khác None nhưng không có thuộc tính tương ứng; P3: None | Không áp dụng |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-132-BB-01` | Phân hoạch | data: P1; key: P1; self.instance: P1 | self.instance = SimpleNamespace(title='Old') | get_with_fallback({'title': 'New'}, 'title') | 'New' (ưu tiên data) | Đúng như kết quả mong đợi | **Pass** |
| `V2-132-BB-02` | Phân hoạch | data: P2 (giá trị falsy); key: P1; self.instance: P1 | self.instance = SimpleNamespace(title='Old') | get_with_fallback({'title': None}, 'title') | None (không fallback về 'Old') | Đúng như kết quả mong đợi | **Pass** |
| `V2-132-BB-03` | Phân hoạch | data: P3; key: P1; self.instance: P1 | self.instance = SimpleNamespace(title='Old') | get_with_fallback({}, 'title') | 'Old' | Đúng như kết quả mong đợi | **Pass** |
| `V2-132-BB-04` | Phân hoạch | data: P3; key: P2; self.instance: P2 | self.instance = SimpleNamespace(other=1) | get_with_fallback({}, 'title') | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-132-BB-05` | Phân hoạch | data: P3; key: P2; self.instance: P3 (None) | self.instance = None | get_with_fallback({}, 'title') | None | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_132_PretalxSerializer_get_with_fallback.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_132_PretalxSerializer_get_with_fallback.py
"""V2-132 (PretalxSerializer.get_with_fallback) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): data, key, self.instance
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.api.serializers.mixins import PretalxSerializer

def test_V2_132_BB_01_key_in_data_overrides_instance():
    s = SimpleNamespace(instance=SimpleNamespace(title="Old"))
    assert PretalxSerializer.get_with_fallback(s, {"title": "New"}, "title") == "New"

def test_V2_132_BB_02_key_in_data_falsy_value_not_overridden():
    s = SimpleNamespace(instance=SimpleNamespace(title="Old"))
    assert PretalxSerializer.get_with_fallback(s, {"title": None}, "title") is None

def test_V2_132_BB_03_key_missing_falls_back_to_instance_attr():
    s = SimpleNamespace(instance=SimpleNamespace(title="Old"))
    assert PretalxSerializer.get_with_fallback(s, {}, "title") == "Old"

def test_V2_132_BB_04_key_missing_instance_lacks_attr():
    s = SimpleNamespace(instance=SimpleNamespace(other=1))
    assert PretalxSerializer.get_with_fallback(s, {}, "title") is None

def test_V2_132_BB_05_key_missing_instance_is_none():
    s = SimpleNamespace(instance=None)
    assert PretalxSerializer.get_with_fallback(s, {}, "title") is None
```
