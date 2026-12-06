# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-324` (`VerifyView.get_success_url`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/auth.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_324_VerifyView_get_success_url.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.user == user | P1: cùng user; P2: khác user/anonymous | — |
| Session['verification_next'] | P1: có URL; P2: thiếu hoặc rỗng -> dùng target | — |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-324-BB-01` | Phân hoạch | request.user == user: P1; session['verification_next']: P1 | request.user=u; session['verification_next']='/orga/event/demo/' | get_success_url(u) | Trả về '/orga/event/demo/'; khóa verification_next bị xóa khỏi session | Đúng như kết quả mong đợi | **Pass** |
| `V2-324-BB-02` | Phân hoạch | session['verification_next']: P2 | request.user=u; session['verification_next']='' | get_success_url(u) | Trả về reverse('orga:event.list'); khóa bị pop | Đúng như kết quả mong đợi | **Pass** |
| `V2-324-BB-03` | Phân hoạch | request.user == user: P2 | request.user=AnonymousUser; session có verification_next | get_success_url(u) | Trả về reverse('orga:login') + '?next=' + quote(reverse('orga:event.list')); session không bị pop | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_324_VerifyView_get_success_url.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_324_VerifyView_get_success_url.py
"""V2-324 (VerifyView.get_success_url) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.user == user, session['verification_next']
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from urllib.parse import quote

import pytest
from django.contrib.auth.models import AnonymousUser
from django.test import RequestFactory
from django.urls import reverse

from pretalx.orga.views.auth import VerifyView


def _make_view(request_user, verification_next=None):
    request = RequestFactory().get("/orga/verify/")
    request.user = request_user
    request.session = {}
    if verification_next is not None:
        request.session["verification_next"] = verification_next
    view = VerifyView()
    view.request = request
    return view, request


@pytest.mark.parametrize(
    "nxt, expected",
    [("/orga/event/demo/", "/orga/event/demo/"), ("", None)],
    ids=["V2-324-BB-01", "V2-324-BB-02"],
)
def test_verify_success_url_same_user(nxt, expected):
    u = SimpleNamespace(pk=1)
    view, request = _make_view(request_user=u, verification_next=nxt)
    result = view.get_success_url(u)
    assert result == (expected or reverse("orga:event.list"))
    assert "verification_next" not in request.session


def test_V2_324_BB_03():
    u = SimpleNamespace(pk=1)
    view, request = _make_view(request_user=AnonymousUser(), verification_next="/x/")
    result = view.get_success_url(u)
    assert result == reverse("orga:login") + "?next=" + quote(reverse("orga:event.list"))
    assert request.session["verification_next"] == "/x/"
```
