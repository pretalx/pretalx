# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-395` (`Submission.score_categories`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/models/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_395_Submission_score_categories.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.track | P1: None (không thuộc track nào); P2: đối tượng track cụ thể | — |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-395-BB-01` | Phân hoạch | self.track: P1 | self.event.score_categories.filter(...).order_by("id") được stub | track=None | Gọi filter(Q(limit_tracks__isnull=True), active=True).order_by("id") và trả về kết quả | Đúng như kết quả mong đợi | **Pass** |
| `V2-395-BB-02` | Phân hoạch | self.track: P2 | self.event.score_categories.filter(...).order_by("id") được stub | track=track_obj | Gọi filter(Q(limit_tracks__isnull=True) \| Q(limit_tracks__in=[track_obj]), active=True).order_by("id") và trả về kết quả | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_395_Submission_score_categories.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_395_Submission_score_categories.py
"""V2-395 (Submission.score_categories) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.track
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from django.db import models

from pretalx.submission.models.submission import Submission

def _make_submission(track):
    ordered_qs = object()
    filtered_qs = SimpleNamespace(order_by=MagicMock(return_value=ordered_qs))
    score_categories = SimpleNamespace(filter=MagicMock(return_value=filtered_qs))
    sub = SimpleNamespace(
        track=track,
        event=SimpleNamespace(score_categories=score_categories),
    )
    return sub, score_categories, filtered_qs, ordered_qs

def test_V2_395_BB_01_without_track():
    sub, score_categories, filtered_qs, ordered_qs = _make_submission(None)

    result = Submission.score_categories.func(sub)

    assert result is ordered_qs
    score_categories.filter.assert_called_once_with(
        models.Q(limit_tracks__isnull=True), active=True
    )
    filtered_qs.order_by.assert_called_once_with("id")

def test_V2_395_BB_02_with_track():
    track = object()
    sub, score_categories, filtered_qs, ordered_qs = _make_submission(track)

    result = Submission.score_categories.func(sub)

    assert result is ordered_qs
    expected_q = models.Q(limit_tracks__isnull=True) | models.Q(limit_tracks__in=[track])
    score_categories.filter.assert_called_once_with(expected_q, active=True)
    filtered_qs.order_by.assert_called_once_with("id")
```
