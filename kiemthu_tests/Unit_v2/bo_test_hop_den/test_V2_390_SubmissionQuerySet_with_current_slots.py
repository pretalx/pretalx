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
