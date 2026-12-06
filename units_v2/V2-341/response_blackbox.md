# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-341` (`ComposeTeamsMail.form_valid`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/mails.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_341_ComposeTeamsMail_form_valid.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.request.POST.get("action") | P1: "preview" → ủy quyền cho super().form_valid(form); P2: khác "preview" (vd "send" hoặc không có khóa "action") → lưu form, gắn thông báo và chuyển hướng | Không có (mọi chuỗi khác "preview" đều đi nhánh gửi email) |
| Form (form.save()) | P1: trả về danh sách có email đã gửi (vd 2 email); P2: trả về danh sách rỗng ([]) | Không có (giả định form đã qua kiểm tra hợp lệ) |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-341-BB-01` | Phân hoạch | action: P1 | super().form_valid trả về HttpResponse("preview") | POST={"action": "preview"}, form hợp lệ | Trả về response từ super().form_valid(form); không gọi form.save(), không gọi messages.success | Đúng như kết quả mong đợi | **Pass** |
| `V2-341-BB-02` | Phân hoạch | action: P2 ("send"); form: P1 | form.save() trả về [m1, m2]; get_success_url() trả về "/orga/mails/" | POST={"action": "send"}, form hợp lệ | Gọi form.save(), gắn messages.success "2 emails have been sent.", trả về redirect tới "/orga/mails/" (302) | Đúng như kết quả mong đợi | **Pass** |
| `V2-341-BB-03` | Phân hoạch | action: P2 (thiếu khóa "action"); form: P2 | form.save() trả về []; get_success_url() trả về "/orga/mails/" | POST={}, form hợp lệ | Gọi form.save(), gắn messages.success "0 emails have been sent.", trả về redirect tới "/orga/mails/" (302) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_341_ComposeTeamsMail_form_valid.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_341_ComposeTeamsMail_form_valid.py
"""V2-341 (ComposeTeamsMail.form_valid) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.request.POST.get("action"), form (form.save())
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from django.http import HttpResponse

from django.test import RequestFactory

from pretalx.orga.views import mails as mails_views

from pretalx.orga.views.mails import ComposeMailBaseView, ComposeTeamsMail

pytestmark = pytest.mark.unit

def _make_view(post_data, success_url="/orga/mails/"):
    view = ComposeTeamsMail()
    view.request = RequestFactory().post("/orga/mails/teams/", data=post_data)
    view.get_success_url = lambda: success_url
    return view

def test_V2_341_BB_01_preview_delegates_to_super(monkeypatch):
    preview_resp = HttpResponse("preview")
    super_mock = MagicMock(return_value=preview_resp)
    msg_mock = MagicMock()
    monkeypatch.setattr(ComposeMailBaseView, "form_valid", super_mock)
    monkeypatch.setattr(mails_views.messages, "success", msg_mock)

    view = _make_view({"action": "preview"})
    form = MagicMock()

    result = view.form_valid(form)

    assert result is preview_resp
    super_mock.assert_called_once_with(form)
    form.save.assert_not_called()
    msg_mock.assert_not_called()

def test_V2_341_BB_02_send_saves_and_redirects_with_count(monkeypatch):
    msg_mock = MagicMock()
    monkeypatch.setattr(mails_views.messages, "success", msg_mock)

    view = _make_view({"action": "send"}, success_url="/orga/mails/")
    form = SimpleNamespace(save=MagicMock(return_value=["m1", "m2"]))

    result = view.form_valid(form)

    form.save.assert_called_once_with()
    msg_mock.assert_called_once_with(view.request, "2 emails have been sent.")
    assert result.status_code == 302
    assert result.url == "/orga/mails/"

def test_V2_341_BB_03_missing_action_sends_zero_emails(monkeypatch):
    msg_mock = MagicMock()
    monkeypatch.setattr(mails_views.messages, "success", msg_mock)

    view = _make_view({}, success_url="/orga/mails/")
    form = SimpleNamespace(save=MagicMock(return_value=[]))

    result = view.form_valid(form)

    form.save.assert_called_once_with()
    msg_mock.assert_called_once_with(view.request, "0 emails have been sent.")
    assert result.status_code == 302
    assert result.url == "/orga/mails/"
```
