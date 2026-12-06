# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-356` (`SubmissionSignup.post`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_356_SubmissionSignup_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.capacity_form | P1: is_valid() == True → lưu form, ghi message thành công, redirect về signup | P2: is_valid() == False → không lưu, gọi self.get(request, *args, **kwargs) |
| Request, *args, **tham số bổ sung | P1: đối số request + args/kwargs truyền qua self.get(...) khi form không hợp lệ | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-356-BB-01` | Phân hoạch | self.capacity_form: P1 | messages.success được stub; submission.orga_urls.signup = "/orga/ev/submissions/ABC/signup/" | capacity_form.is_valid() -> True, request=req | Gọi form.save(), gọi messages.success(self.request, phrases.base.saved), trả về redirect 302 tới "/orga/ev/submissions/ABC/signup/"; không gọi self.get | Đúng như kết quả mong đợi | **Pass** |
| `V2-356-BB-02` | Phân hoạch | self.capacity_form: P2; request, *args, **kwargs: P1 | messages.success được stub; self.get trả về sentinel response | capacity_form.is_valid() -> False, post(req, "arg1", kw="v1") | Không gọi form.save() hay messages.success; gọi self.get(req, "arg1", kw="v1") và trả về kết quả của nó | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_356_SubmissionSignup_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_356_SubmissionSignup_post.py
"""V2-356 (SubmissionSignup.post) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.capacity_form, request, *args, **kwargs
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.common.text.phrases import phrases

from pretalx.orga.views import submission as submission_views

from pretalx.orga.views.submission import SubmissionSignup

pytestmark = pytest.mark.unit

def test_V2_356_BB_01(monkeypatch):
    msg_calls = []
    monkeypatch.setattr(
        submission_views.messages,
        "success",
        lambda req, msg: msg_calls.append((req, msg)),
    )

    form = MagicMock()
    form.is_valid.return_value = True
    req = SimpleNamespace()
    get_mock = MagicMock()
    view = SimpleNamespace(
        capacity_form=form,
        request=req,
        submission=SimpleNamespace(
            orga_urls=SimpleNamespace(signup="/orga/ev/submissions/ABC/signup/")
        ),
        get=get_mock,
    )

    resp = SubmissionSignup.post(view, req)

    form.save.assert_called_once_with()
    assert msg_calls == [(req, phrases.base.saved)]
    assert resp.status_code == 302
    assert resp.url == "/orga/ev/submissions/ABC/signup/"
    get_mock.assert_not_called()

def test_V2_356_BB_02(monkeypatch):
    msg_calls = []
    monkeypatch.setattr(
        submission_views.messages,
        "success",
        lambda req, msg: msg_calls.append((req, msg)),
    )

    form = MagicMock()
    form.is_valid.return_value = False
    req = SimpleNamespace()
    sentinel = object()
    get_mock = MagicMock(return_value=sentinel)
    view = SimpleNamespace(
        capacity_form=form,
        request=req,
        submission=SimpleNamespace(
            orga_urls=SimpleNamespace(signup="/orga/ev/submissions/ABC/signup/")
        ),
        get=get_mock,
    )

    resp = SubmissionSignup.post(view, req, "arg1", kw="v1")

    assert resp is sentinel
    form.save.assert_not_called()
    assert msg_calls == []
    get_mock.assert_called_once_with(req, "arg1", kw="v1")
```
