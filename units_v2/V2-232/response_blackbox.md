# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-232` (`SubmissionsEditView.get`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/cfp/views/user.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_232_SubmissionsEditView_get.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Is_htmx(request) (header HX-Request) | P1: True (request HTMX); P2: False (request thường) | không có |
| Get_htmx_target(request) (header HX-Target) | P1: bắt đầu bằng 'table-content' (vd. 'table-content', 'table-content-signups'); P2: không bắt đầu bằng 'table-content' (vd. 'other-panel', '') | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-232-BB-01` | Phân hoạch | is_htmx: P1; HX-Target: P1 | HX-Request: true; HX-Target: table-content-1; path=/ev/me/submissions/ABC/?sort=state | view.get(request) | Render 'common/includes/table.html#table-content' với {'table': signup_table}, đặt self.object, gắn HX-Push-Url bằng full path | Đúng như kết quả mong đợi | **Pass** |
| `V2-232-BB-02` | Phân hoạch | is_htmx: P1; HX-Target: P2 | HX-Request: true; HX-Target: sidebar | view.get(request) | Ủy quyền và trả về kết quả từ super().get(request) | Đúng như kết quả mong đợi | **Pass** |
| `V2-232-BB-03` | Phân hoạch | is_htmx: P2; HX-Target: P1 | Không có HX-Request; HX-Target: table-content | view.get(request) | Ủy quyền và trả về kết quả từ super().get(request) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_232_SubmissionsEditView_get.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_232_SubmissionsEditView_get.py
"""V2-232 (SubmissionsEditView.get) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): is_htmx(request) (header HX-Request), get_htmx_target(request) (header HX-Target)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest

from django.http import HttpResponse

from django.test import RequestFactory

from django.views.generic import UpdateView

from pretalx.cfp.views import user as user_views

from pretalx.cfp.views.user import SubmissionsEditView

pytestmark = pytest.mark.unit

def test_V2_232_BB_01_htmx_table_content_renders_partial(monkeypatch):
    rf = RequestFactory()
    request = rf.get(
        "/ev/me/submissions/ABC/?sort=state",
        HTTP_HX_REQUEST="true",
        HTTP_HX_TARGET="table-content-1",
    )
    fake_obj = object()
    fake_table = object()
    captured = {}

    def fake_render(req, template_name, context):
        captured["req"] = req
        captured["template"] = template_name
        captured["context"] = context
        return HttpResponse("partial-table")

    monkeypatch.setattr(user_views, "render", fake_render)

    view = SubmissionsEditView()
    view.get_object = lambda: fake_obj
    view.__dict__["signup_table"] = fake_table

    response = view.get(request)

    assert view.object is fake_obj
    assert captured["req"] is request
    assert captured["template"] == "common/includes/table.html#table-content"
    assert captured["context"] == {"table": fake_table}
    assert response["HX-Push-Url"] == "/ev/me/submissions/ABC/?sort=state"
    assert response.content == b"partial-table"

def test_V2_232_BB_02_htmx_other_target_delegates_to_super(monkeypatch):
    rf = RequestFactory()
    request = rf.get(
        "/ev/me/submissions/ABC/",
        HTTP_HX_REQUEST="true",
        HTTP_HX_TARGET="sidebar",
    )
    super_resp = HttpResponse("full-page")
    monkeypatch.setattr(UpdateView, "get", lambda self, req, *a, **kw: super_resp)

    view = SubmissionsEditView()
    response = view.get(request)
    assert response is super_resp

def test_V2_232_BB_03_non_htmx_request_delegates_to_super(monkeypatch):
    rf = RequestFactory()
    request = rf.get(
        "/ev/me/submissions/ABC/",
        HTTP_HX_TARGET="table-content",
    )
    super_resp = HttpResponse("full-page")
    monkeypatch.setattr(UpdateView, "get", lambda self, req, *a, **kw: super_resp)

    view = SubmissionsEditView()
    response = view.get(request)
    assert response is super_resp
```
