# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-390` (`SubmissionQuerySet.with_current_slots`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/models/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_390_SubmissionQuerySet_with_current_slots.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Event.current_schedule | P1: None (sự kiện chưa có lịch hiện tại); P2: đối tượng schedule hợp lệ có talks.select_related("room") | — |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-390-BB-01` | Phân hoạch | event.current_schedule: P1 | qs là QuerySet giả có prefetch_related | with_current_slots(qs | event(current_schedule=None)) | Trả về chính qs, không gọi prefetch_related | **Đúng như kết quả mong đợi** |
| `V2-390-BB-02` | Phân hoạch | event.current_schedule: P2 | event.current_schedule.talks.select_related("room") trả về talks_qs; models.Prefetch được stub | with_current_slots(qs | event) | Gọi talks.select_related("room"), tạo Prefetch("slots", queryset=talks_qs, to_attr="_prefetched_current_slots"), gọi và trả về qs.prefetch_related(...) | **Đúng như kết quả mong đợi** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_390_SubmissionQuerySet_with_current_slots.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_390_SubmissionQuerySet_with_current_slots.py
"""V2-390 (SubmissionQuerySet.with_current_slots) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): event.current_schedule
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from pretalx.submission.models import submission as submission_mod

from pretalx.submission.models.submission import SubmissionQuerySet

def test_V2_390_BB_01_no_current_schedule_returns_self():
    qs = SimpleNamespace(prefetch_related=MagicMock())
    event = SimpleNamespace(current_schedule=None)

    result = SubmissionQuerySet.with_current_slots(qs, event)

    assert result is qs
    qs.prefetch_related.assert_not_called()

def test_V2_390_BB_02_with_current_schedule_prefetches_slots(monkeypatch):
    talks_qs = object()
    prefetch_obj = object()
    prefetch_cls = MagicMock(return_value=prefetch_obj)
    monkeypatch.setattr(submission_mod.models, "Prefetch", prefetch_cls)

    talks = SimpleNamespace(select_related=MagicMock(return_value=talks_qs))
    event = SimpleNamespace(current_schedule=SimpleNamespace(talks=talks))
    prefetched_qs = object()
    qs = SimpleNamespace(prefetch_related=MagicMock(return_value=prefetched_qs))

    result = SubmissionQuerySet.with_current_slots(qs, event)

    assert result is prefetched_qs
    talks.select_related.assert_called_once_with("room")
    prefetch_cls.assert_called_once_with(
        "slots", queryset=talks_qs, to_attr="_prefetched_current_slots"
    )
    qs.prefetch_related.assert_called_once_with(prefetch_obj)
```
