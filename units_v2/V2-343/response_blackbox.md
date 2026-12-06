# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-343` (`TeamView.form_handler`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/organiser.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_343_TeamView_form_handler.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.action | P1: "update"; P2: khác "update" (vd "create", "detail") | Không có |
| Request.POST.get("form") | P1: "invite"; P2: khác "invite" (vd "team" hoặc không có) | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-343-BB-01` | Phân hoạch | action: P1 ("update"); POST["form"]: P1 ("invite") | invite_form_handler trả về response invite_resp | action="update", POST={"form": "invite"} | Gọi self.invite_form_handler(request) và trả về invite_resp; không gọi super().form_handler | Đúng như kết quả mong đợi | **Pass** |
| `V2-343-BB-02` | Phân hoạch | action: P1 ("update"); POST["form"]: P2 ("team") | super().form_handler trả về super_resp | action="update", POST={"form": "team"}, args=("a",), kwargs={"pk": 1} | Gọi super().form_handler(request, "a", pk=1) và trả về super_resp; không gọi invite_form_handler | Đúng như kết quả mong đợi | **Pass** |
| `V2-343-BB-03` | Phân hoạch | action: P2 ("create"); POST["form"]: P1 ("invite") | super().form_handler trả về super_resp | action="create", POST={"form": "invite"} | Gọi super().form_handler(request) và trả về super_resp; không gọi invite_form_handler | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_343_TeamView_form_handler.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_343_TeamView_form_handler.py
"""V2-343 (TeamView.form_handler) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.action, request.POST.get("form")
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from unittest.mock import MagicMock

import pytest

from django.http import HttpResponse

from django.test import RequestFactory

from pretalx.common.views.generic import OrgaCRUDView

from pretalx.orga.views.organiser import TeamView

pytestmark = pytest.mark.unit

def test_V2_343_BB_01_update_and_invite_calls_invite_form_handler(monkeypatch):
    invite_resp = HttpResponse("invite-handled")
    super_mock = MagicMock()
    monkeypatch.setattr(OrgaCRUDView, "form_handler", super_mock)

    view = TeamView()
    view.action = "update"
    view.invite_form_handler = MagicMock(return_value=invite_resp)
    req = RequestFactory().post("/orga/organiser/teams/1/", data={"form": "invite"})

    result = view.form_handler(req)

    assert result is invite_resp
    view.invite_form_handler.assert_called_once_with(req)
    super_mock.assert_not_called()

def test_V2_343_BB_02_update_and_other_form_calls_super(monkeypatch):
    super_resp = HttpResponse("super-handled")
    super_mock = MagicMock(return_value=super_resp)
    monkeypatch.setattr(OrgaCRUDView, "form_handler", super_mock)

    view = TeamView()
    view.action = "update"
    view.invite_form_handler = MagicMock()
    req = RequestFactory().post("/orga/organiser/teams/1/", data={"form": "team"})

    result = view.form_handler(req, "a", pk=1)

    assert result is super_resp
    super_mock.assert_called_once_with(req, "a", pk=1)
    view.invite_form_handler.assert_not_called()

def test_V2_343_BB_03_create_action_even_with_invite_calls_super(monkeypatch):
    super_resp = HttpResponse("super-create")
    super_mock = MagicMock(return_value=super_resp)
    monkeypatch.setattr(OrgaCRUDView, "form_handler", super_mock)

    view = TeamView()
    view.action = "create"
    view.invite_form_handler = MagicMock()
    req = RequestFactory().post("/orga/organiser/teams/new/", data={"form": "invite"})

    result = view.form_handler(req)

    assert result is super_resp
    super_mock.assert_called_once_with(req)
    view.invite_form_handler.assert_not_called()
```
