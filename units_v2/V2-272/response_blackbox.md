# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-272` (`CRUDView.permission_denied`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_272_CRUDView_permission_denied.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.request.event | P1: có event khác None (truthy); P2: không có event hoặc event=None | không có |
| Self.request.user.is_anonymous | P1: True (người dùng ẩn danh); P2: False (đã đăng nhập) | không có |
| Self.request.resolver_match.namespaces | P1: chứa "cfp"; P2: không chứa "cfp" (ví dụ ["orga"]) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-272-BB-01` | Phân hoạch | event: P1; is_anonymous: P1; namespaces: P1 | Stub get_login_redirect trả về redirect response | CRUDView.permission_denied(self_gia) với event=obj, is_anonymous=True, namespaces=["cfp"] | Trả về kết quả của get_login_redirect(self.request) | Đúng như kết quả mong đợi | **Pass** |
| `V2-272-BB-02` | Phân hoạch | event: P2; is_anonymous: P1; namespaces: P1 | self.request không có event (None) | CRUDView.permission_denied(self_gia) | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |
| `V2-272-BB-03` | Phân hoạch | event: P1; is_anonymous: P2; namespaces: P1 | event=obj, is_anonymous=False, namespaces=["cfp"] | CRUDView.permission_denied(self_gia) | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |
| `V2-272-BB-04` | Phân hoạch | event: P1; is_anonymous: P1; namespaces: P2 | event=obj, is_anonymous=True, namespaces=["orga"] | CRUDView.permission_denied(self_gia) | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_272_CRUDView_permission_denied.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_272_CRUDView_permission_denied.py
"""V2-272 (CRUDView.permission_denied) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.request.event, self.request.user.is_anonymous, self.request.resolver_match.namespaces
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from django.http import Http404, HttpResponseRedirect

from pretalx.common.views import generic as generic_module

from pretalx.common.views.generic import CRUDView

def test_V2_272_BB_01_cfp_anonymous_with_event_redirects(monkeypatch):
    redirect_resp = HttpResponseRedirect("/login/")
    seen = []

    def stub_login_redirect(req):
        seen.append(req)
        return redirect_resp

    monkeypatch.setattr(generic_module, "get_login_redirect", stub_login_redirect)
    request = SimpleNamespace(
        event=SimpleNamespace(slug="demo"),
        user=SimpleNamespace(is_anonymous=True),
        resolver_match=SimpleNamespace(namespaces=["cfp"]),
    )
    view = SimpleNamespace(request=request)

    assert CRUDView.permission_denied(view) is redirect_resp
    assert seen == [request]

@pytest.mark.parametrize(
    ("event", "is_anonymous", "namespaces"),
    [
        (None, True, ["cfp"]),
        (SimpleNamespace(slug="demo"), False, ["cfp"]),
        (SimpleNamespace(slug="demo"), True, ["orga"]),
    ],
    ids=["V2-272-BB-02", "V2-272-BB-03", "V2-272-BB-04"],
)
def test_permission_denied_raises_404(event, is_anonymous, namespaces):
    request = SimpleNamespace(
        event=event,
        user=SimpleNamespace(is_anonymous=is_anonymous),
        resolver_match=SimpleNamespace(namespaces=namespaces),
    )
    view = SimpleNamespace(request=request)

    with pytest.raises(Http404):
        CRUDView.permission_denied(view)
```
