# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-271` (`handle_csrf_failure`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/views/errors.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_271_handle_csrf_failure.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request | P1: request API (path_info bắt đầu bằng "/api/") → trả về JSON 403; P2: request web thường (path_info không bắt đầu bằng "/api/") → render trang lỗi CSRF trong ngữ cảnh event | không có (mọi đối tượng có path_info đều đi vào P1 hoặc P2) |
| Reason | P1: mặc định "" (chuỗi rỗng); P2: chuỗi lý do không rỗng (ví dụ "CSRF cookie not set.") | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-271-BB-01` | Phân hoạch | request: P1; reason: P2 | Request GET /api/events/ | handle_csrf_failure(request, reason="Bad token") | Trả về JsonResponse status 403 với body {"detail": "CSRF Failed: Bad token"} và Access-Control-Allow-Origin: * | Đúng như kết quả mong đợi | **Pass** |
| `V2-271-BB-02` | Phân hoạch | request: P1; reason: P1 | Request POST /api/submissions/ | handle_csrf_failure(request) | Trả về JsonResponse status 403 với body {"detail": "CSRF Failed: "} | Đúng như kết quả mong đợi | **Pass** |
| `V2-271-BB-03` | Phân hoạch | request: P2; reason: P2 | Request POST /orga/event/, stub _render_in_event_context và csrf.csrf_failure | handle_csrf_failure(request, reason="Missing token") | Gọi _render_in_event_context thực thi csrf.csrf_failure(request, "Missing token") và trả về response tương ứng | Đúng như kết quả mong đợi | **Pass** |
| `V2-271-BB-04` | Phân hoạch | request: P2; reason: P1 | Request POST /cfp/, stub _render_in_event_context và csrf.csrf_failure | handle_csrf_failure(request) | Gọi _render_in_event_context thực thi csrf.csrf_failure(request, "") và trả về response tương ứng | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_271_handle_csrf_failure.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_271_handle_csrf_failure.py
"""V2-271 (handle_csrf_failure) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request, reason
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import json

from django.http import HttpResponse

from django.test import RequestFactory

from pretalx.common.views import errors as errors_module

from pretalx.common.views.errors import handle_csrf_failure

def test_V2_271_BB_01_api_request_with_reason():
    request = RequestFactory().get("/api/events/")
    response = handle_csrf_failure(request, reason="Bad token")
    assert response.status_code == 403
    assert json.loads(response.content) == {"detail": "CSRF Failed: Bad token"}
    assert response["Access-Control-Allow-Origin"] == "*"

def test_V2_271_BB_02_api_request_default_reason():
    request = RequestFactory().post("/api/submissions/")
    response = handle_csrf_failure(request)
    assert response.status_code == 403
    assert json.loads(response.content) == {"detail": "CSRF Failed: "}

def test_V2_271_BB_03_web_request_with_reason(monkeypatch):
    request = RequestFactory().post("/orga/event/")
    expected = HttpResponse("csrf html", status=403)
    seen = {}

    def fake_csrf_failure(req, reason):
        seen["req"] = req
        seen["reason"] = reason
        return expected

    def fake_render(req, render_fn):
        seen["render_req"] = req
        return render_fn()

    monkeypatch.setattr(errors_module.csrf, "csrf_failure", fake_csrf_failure)
    monkeypatch.setattr(errors_module, "_render_in_event_context", fake_render)

    response = handle_csrf_failure(request, reason="Missing token")
    assert response is expected
    assert seen == {
        "render_req": request,
        "req": request,
        "reason": "Missing token",
    }

def test_V2_271_BB_04_web_request_default_reason(monkeypatch):
    request = RequestFactory().post("/cfp/")
    expected = HttpResponse("csrf default", status=403)
    seen = {}

    monkeypatch.setattr(
        errors_module.csrf,
        "csrf_failure",
        lambda req, reason: (seen.update(req=req, reason=reason) or expected),
    )
    monkeypatch.setattr(
        errors_module,
        "_render_in_event_context",
        lambda req, render_fn: render_fn(),
    )

    response = handle_csrf_failure(request)
    assert response is expected
    assert seen == {"req": request, "reason": ""}
```
