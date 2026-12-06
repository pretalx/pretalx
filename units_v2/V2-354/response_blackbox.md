# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-354` (`SubmissionContent.new_speaker_form`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_354_SubmissionContent_new_speaker_form.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.submission | P1: falsy (None) → khởi tạo AddSpeakerForm; P2: truthy (có submission) → trả về None | không có |
| Self.request.method | P1: "POST" → truyền data=self.request.POST; P2: khác "POST" (ví dụ "GET") → truyền data=None | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-354-BB-01` | Phân hoạch | self.submission: P1; self.request.method: P1 | AddSpeakerForm được stub để ghi nhận tham số | self.submission=None, request.method="POST", request.POST={"speaker-email": "a@b.com"}, request.event=event | Trả về kết quả AddSpeakerForm(data=request.POST, event=event, prefix="speaker") | Đúng như kết quả mong đợi | **Pass** |
| `V2-354-BB-02` | Phân hoạch | self.submission: P1; self.request.method: P2 | AddSpeakerForm được stub để ghi nhận tham số | self.submission=None, request.method="GET", request.POST={"ignored": "1"}, request.event=event | Trả về kết quả AddSpeakerForm(data=None, event=event, prefix="speaker") | Đúng như kết quả mong đợi | **Pass** |
| `V2-354-BB-03` | Phân hoạch | self.submission: P2 | AddSpeakerForm được stub để kiểm tra không bị gọi | self.submission=SimpleNamespace(pk=1), request.method="POST", request.event=event | Trả về None, không gọi AddSpeakerForm | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_354_SubmissionContent_new_speaker_form.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_354_SubmissionContent_new_speaker_form.py
"""V2-354 (SubmissionContent.new_speaker_form) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.submission, self.request.method
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.orga.views import submission as submission_views

from pretalx.orga.views.submission import SubmissionContent

pytestmark = pytest.mark.unit

def _eval_new_speaker_form(view):
    return SubmissionContent.new_speaker_form.__get__(view, SubmissionContent)

def test_V2_354_BB_01(monkeypatch):
    captured = {}
    sentinel = object()

    def fake_add_speaker_form(**kwargs):
        captured.update(kwargs)
        return sentinel

    monkeypatch.setattr(submission_views, "AddSpeakerForm", fake_add_speaker_form)
    event = SimpleNamespace(slug="ev1")
    post_data = {"speaker-email": "a@b.com"}
    view = SimpleNamespace(
        submission=None,
        request=SimpleNamespace(method="POST", POST=post_data, event=event),
    )

    result = _eval_new_speaker_form(view)

    assert result is sentinel
    assert captured == {"data": post_data, "event": event, "prefix": "speaker"}

def test_V2_354_BB_02(monkeypatch):
    captured = {}
    sentinel = object()

    def fake_add_speaker_form(**kwargs):
        captured.update(kwargs)
        return sentinel

    monkeypatch.setattr(submission_views, "AddSpeakerForm", fake_add_speaker_form)
    event = SimpleNamespace(slug="ev1")
    view = SimpleNamespace(
        submission=None,
        request=SimpleNamespace(method="GET", POST={"ignored": "1"}, event=event),
    )

    result = _eval_new_speaker_form(view)

    assert result is sentinel
    assert captured == {"data": None, "event": event, "prefix": "speaker"}

def test_V2_354_BB_03(monkeypatch):
    called = False

    def fake_add_speaker_form(**kwargs):
        nonlocal called
        called = True
        return object()

    monkeypatch.setattr(submission_views, "AddSpeakerForm", fake_add_speaker_form)
    view = SimpleNamespace(
        submission=SimpleNamespace(pk=1),
        request=SimpleNamespace(method="POST", POST={}, event=SimpleNamespace()),
    )

    result = _eval_new_speaker_form(view)

    assert result is None
    assert called is False
```
