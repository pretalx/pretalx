# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-279` (`OrgaCRUDView.get_generic_permission_object`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_279_OrgaCRUDView_get_generic_permission_object.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.event | P1: có đối tượng sự kiện (truthy) → trả về self.event; P2: None (falsy) → xét self.request.organiser | không có |
| Self.request (thuộc tính organiser, khi self.event là None) | P1: có thuộc tính organiser khác None → trả về organiser; P2: không có thuộc tính organiser hoặc organiser=None → trả về None | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-279-BB-01` | Phân hoạch | self.event: P1 | self.event = event_obj, self.request = SimpleNamespace(organiser=org_obj) | OrgaCRUDView.get_generic_permission_object(view) | Trả về event_obj | Đúng như kết quả mong đợi | **Pass** |
| `V2-279-BB-02` | Phân hoạch | self.event: P2; self.request.organiser: P1 | self.event = None, self.request = SimpleNamespace(organiser=org_obj) | OrgaCRUDView.get_generic_permission_object(view) | Trả về org_obj | Đúng như kết quả mong đợi | **Pass** |
| `V2-279-BB-03` | Phân hoạch | self.event: P2; self.request.organiser: P2 | self.event = None, self.request = SimpleNamespace() (không có thuộc tính organiser) | OrgaCRUDView.get_generic_permission_object(view) | Trả về None | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_279_OrgaCRUDView_get_generic_permission_object.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_279_OrgaCRUDView_get_generic_permission_object.py
"""V2-279 (OrgaCRUDView.get_generic_permission_object) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.event, self.request (thuộc tính organiser, khi self.event là None)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.common.views.generic import OrgaCRUDView

def test_V2_279_BB_01_returns_event_when_present():
    event = SimpleNamespace(slug="conf-2026")
    organiser = SimpleNamespace(slug="org-1")
    view = SimpleNamespace(event=event, request=SimpleNamespace(organiser=organiser))

    result = OrgaCRUDView.get_generic_permission_object(view)

    assert result is event

def test_V2_279_BB_02_returns_request_organiser_when_event_none():
    organiser = SimpleNamespace(slug="org-1")
    view = SimpleNamespace(event=None, request=SimpleNamespace(organiser=organiser))

    result = OrgaCRUDView.get_generic_permission_object(view)

    assert result is organiser

def test_V2_279_BB_03_returns_none_when_no_event_and_no_organiser():
    view = SimpleNamespace(event=None, request=SimpleNamespace())

    result = OrgaCRUDView.get_generic_permission_object(view)

    assert result is None
```
