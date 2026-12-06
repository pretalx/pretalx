# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-277` (`CRUDView.get_generic_title`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_277_CRUDView_get_generic_title.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Instance | P1: đối tượng truthy → trả về str(instance); P2: None (mặc định) hoặc falsy → trả về self.model._meta.object_name | không có |
| Self.model._meta.object_name | P1: chuỗi tên model (ví dụ "Room") | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-277-BB-01` | Phân hoạch | instance: P1 | instance có __str__ trả về "Main Hall" | CRUDView.get_generic_title(self_gia, instance=obj) | Trả về "Main Hall" | Đúng như kết quả mong đợi | **Pass** |
| `V2-277-BB-02` | Phân hoạch | instance: P2 (None); model: P1 | self.model._meta.object_name = "Room" | CRUDView.get_generic_title(self_gia) | Trả về "Room" | Đúng như kết quả mong đợi | **Pass** |
| `V2-277-BB-03` | Phân hoạch | instance: P2 (falsy ""); model: P1 | self.model._meta.object_name = "Track" | CRUDView.get_generic_title(self_gia, instance="") | Trả về "Track" | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_277_CRUDView_get_generic_title.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_277_CRUDView_get_generic_title.py
"""V2-277 (CRUDView.get_generic_title) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): instance, self.model._meta.object_name
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.common.views.generic import CRUDView

class _NamedObject:
    def __init__(self, label):
        self.label = label

    def __str__(self):
        return self.label

def test_V2_277_BB_01_truthy_instance_returns_str():
    view = SimpleNamespace(
        model=SimpleNamespace(_meta=SimpleNamespace(object_name="Room"))
    )
    assert CRUDView.get_generic_title(view, instance=_NamedObject("Main Hall")) == "Main Hall"

def test_V2_277_BB_02_none_instance_returns_model_object_name():
    view = SimpleNamespace(
        model=SimpleNamespace(_meta=SimpleNamespace(object_name="Room"))
    )
    assert CRUDView.get_generic_title(view) == "Room"

def test_V2_277_BB_03_falsy_instance_returns_model_object_name():
    view = SimpleNamespace(
        model=SimpleNamespace(_meta=SimpleNamespace(object_name="Track"))
    )
    assert CRUDView.get_generic_title(view, instance="") == "Track"
```
