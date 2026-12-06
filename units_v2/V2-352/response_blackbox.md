# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-352` (`SubmissionSpeakers.post`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_352_SubmissionSpeakers_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.user.has_perm("submission.update_submission", self.object) | P1: True (có quyền cập nhật bài nộp) → gọi super().post(request, *args, **kwargs) | P2: False (không có quyền) → ném Http404 |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-352-BB-01` | Phân hoạch | has_perm: P1 (True) | super().post trả về HttpResponse("ok"); user.has_perm trả về True | view.post(request, "x", code="ABC") | Kiểm tra quyền ("submission.update_submission", self.object), gọi super().post(request, "x", code="ABC") và trả về response | Đúng như kết quả mong đợi | **Pass** |
| `V2-352-BB-02` | Phân hoạch | has_perm: P2 (False) | user.has_perm trả về False | view.post(request) | Ném ngoại lệ Http404; không gọi super().post | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_352_SubmissionSpeakers_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_352_SubmissionSpeakers_post.py
"""V2-352 (SubmissionSpeakers.post) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.user.has_perm("submission.update_submission", self.object)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from django.http import Http404, HttpResponse

from django.views.generic import FormView

from pretalx.orga.views.submission import SubmissionSpeakers

pytestmark = pytest.mark.unit

def test_V2_352_BB_01_with_permission_delegates_to_super(monkeypatch):
    super_resp = HttpResponse("ok")
    super_mock = MagicMock(return_value=super_resp)
    monkeypatch.setattr(FormView, "post", super_mock)

    sub_obj = SimpleNamespace(pk=1, code="ABC")
    has_perm = MagicMock(return_value=True)
    req = SimpleNamespace(user=SimpleNamespace(has_perm=has_perm))

    view = SubmissionSpeakers()
    view.object = sub_obj

    result = view.post(req, "x", code="ABC")

    assert result is super_resp
    has_perm.assert_called_once_with("submission.update_submission", sub_obj)
    super_mock.assert_called_once_with(req, "x", code="ABC")

def test_V2_352_BB_02_without_permission_raises_http404(monkeypatch):
    super_mock = MagicMock()
    monkeypatch.setattr(FormView, "post", super_mock)

    sub_obj = SimpleNamespace(pk=1, code="ABC")
    has_perm = MagicMock(return_value=False)
    req = SimpleNamespace(user=SimpleNamespace(has_perm=has_perm))

    view = SubmissionSpeakers()
    view.object = sub_obj

    with pytest.raises(Http404):
        view.post(req)

    has_perm.assert_called_once_with("submission.update_submission", sub_obj)
    super_mock.assert_not_called()
```
