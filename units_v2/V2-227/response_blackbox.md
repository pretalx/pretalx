# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-227` (`VerifyView.get_success_url`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/cfp/views/auth.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_227_VerifyView_get_success_url.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| User so với self.request.user | P1: self.request.user == user (cùng người dùng đã đăng nhập); P2: self.request.user != user (chưa đăng nhập hoặc người dùng khác) | — |
| Self.request.session["verification_next"] | P1: có giá trị URL truthy; P2: không có hoặc falsy (None/"") | — |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-227-BB-01` | Phân hoạch | user: P1 (==); session["verification_next"]: P1 (có giá trị) | request.user = u1, request.event.slug = "demo", request.session = {"verification_next": "/demo/submit/"} | get_success_url(u1) | Trả về "/demo/submit/" và xóa khóa "verification_next" khỏi session | Đúng như kết quả mong đợi | **Pass** |
| `V2-227-BB-02` | Phân hoạch | user: P1 (==); session["verification_next"]: P2 (vắng mặt) | request.user = u1, request.event.slug = "demo", request.session = {} | get_success_url(u1) | Trả về URL reverse("cfp:event.user.submissions", kwargs={"event": "demo"}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-227-BB-03` | Phân hoạch | user: P2 (!=) | request.user = u1, request.event.slug = "demo", request.session = {"verification_next": "/demo/submit/"} | get_success_url(u2) | Trả về build_login_redirect_url(request.event, target), giữ nguyên "verification_next" trong session | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_227_VerifyView_get_success_url.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_227_VerifyView_get_success_url.py
"""V2-227 (VerifyView.get_success_url) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): user so với self.request.user, self.request.session["verification_next"]
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.cfp.views import auth as auth_views

from pretalx.cfp.views.auth import VerifyView

pytestmark = pytest.mark.unit

def test_v2_227_bb_01_same_user_with_verification_next_pops_and_returns(monkeypatch):
    monkeypatch.setattr(
        auth_views,
        "reverse",
        lambda name, kwargs: f"/{kwargs['event']}/me/submissions/",
    )
    user = SimpleNamespace(pk=1)
    session = {"verification_next": "/demo/submit/"}
    view = SimpleNamespace(
        request=SimpleNamespace(
            user=user,
            event=SimpleNamespace(slug="demo"),
            session=session,
        )
    )

    result = VerifyView.get_success_url(view, user)

    assert result == "/demo/submit/"
    assert "verification_next" not in session

def test_v2_227_bb_02_same_user_without_verification_next_returns_target(monkeypatch):
    monkeypatch.setattr(
        auth_views,
        "reverse",
        lambda name, kwargs: f"/{kwargs['event']}/me/submissions/",
    )
    user = SimpleNamespace(pk=1)
    view = SimpleNamespace(
        request=SimpleNamespace(
            user=user,
            event=SimpleNamespace(slug="demo"),
            session={},
        )
    )

    result = VerifyView.get_success_url(view, user)

    assert result == "/demo/me/submissions/"

def test_v2_227_bb_03_different_user_returns_login_redirect(monkeypatch):
    monkeypatch.setattr(
        auth_views,
        "reverse",
        lambda name, kwargs: f"/{kwargs['event']}/me/submissions/",
    )
    monkeypatch.setattr(
        auth_views,
        "build_login_redirect_url",
        lambda event, target: f"/{event.slug}/login/?next={target}",
    )
    u1 = SimpleNamespace(pk=1)
    u2 = SimpleNamespace(pk=2)
    session = {"verification_next": "/demo/submit/"}
    view = SimpleNamespace(
        request=SimpleNamespace(
            user=u1,
            event=SimpleNamespace(slug="demo"),
            session=session,
        )
    )

    result = VerifyView.get_success_url(view, u2)

    assert result == "/demo/login/?next=/demo/me/submissions/"
    assert session["verification_next"] == "/demo/submit/"
```
