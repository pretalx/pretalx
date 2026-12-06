# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-276` (`CRUDView.reverse`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_276_CRUDView_reverse.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.namespace | P1: chuỗi không rỗng (ví dụ "orga") → thêm tiền tố "{namespace}:"; P2: None hoặc "" → không thêm tiền tố | không có |
| Action | P1: tên hành động hợp lệ (ví dụ "update", "list") | không có |
| Instance | P1: đối tượng khác None (chuyển sang get_reverse_kwargs); P2: None (mặc định) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-276-BB-01` | Phân hoạch | namespace: P1 ("orga"); action: P1; instance: P1 | Stub reverse, self.url_name="rooms", self.get_reverse_kwargs trả về {"pk": 5} | CRUDView.reverse(self_gia, "update", instance=obj) | Gọi reverse("orga:rooms.update", kwargs={"pk": 5}) và trả về URL từ reverse | Đúng như kết quả mong đợi | **Pass** |
| `V2-276-BB-02` | Phân hoạch | namespace: P2 (None); action: P1; instance: P2 (None) | Stub reverse, self.url_name="rooms", self.get_reverse_kwargs trả về {} | CRUDView.reverse(self_gia, "list") | Gọi reverse("rooms.list", kwargs={}) và trả về URL từ reverse | Đúng như kết quả mong đợi | **Pass** |
| `V2-276-BB-03` | Phân hoạch | namespace: P2 (""); action: P1; instance: P2 (None) | Stub reverse, self.url_name="tracks", self.get_reverse_kwargs trả về {} | CRUDView.reverse(self_gia, "create") | Gọi reverse("tracks.create", kwargs={}) và trả về URL từ reverse | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_276_CRUDView_reverse.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_276_CRUDView_reverse.py
"""V2-276 (CRUDView.reverse) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.namespace, action, instance
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.common.views import generic as generic_module

from pretalx.common.views.generic import CRUDView

@pytest.mark.parametrize(
    ("namespace", "url_name", "action", "instance", "rev_kwargs", "expected_url_name"),
    [
        ("orga", "rooms", "update", SimpleNamespace(pk=5), {"pk": 5}, "orga:rooms.update"),
        (None, "rooms", "list", None, {}, "rooms.list"),
        ("", "tracks", "create", None, {}, "tracks.create"),
    ],
    ids=["V2-276-BB-01", "V2-276-BB-02", "V2-276-BB-03"],
)
def test_crud_view_reverse_partitions(
    monkeypatch, namespace, url_name, action, instance, rev_kwargs, expected_url_name
):
    captured = {}

    def stub_reverse(name, kwargs=None):
        captured["name"] = name
        captured["kwargs"] = kwargs
        return f"/fake/{name}"

    monkeypatch.setattr(generic_module, "reverse", stub_reverse)
    view = SimpleNamespace(
        url_name=url_name,
        namespace=namespace,
        get_reverse_kwargs=MagicMock(return_value=rev_kwargs),
    )

    result = CRUDView.reverse(view, action, instance=instance)
    assert result == f"/fake/{expected_url_name}"
    assert captured == {"name": expected_url_name, "kwargs": rev_kwargs}
    view.get_reverse_kwargs.assert_called_once_with(action, instance)
```
