"""V2-229 (SubmissionsListView.drafts) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: Danh sách bản nháp trả về từ truy vấn, `self.request.event` & `self.request.user` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-229 (SubmissionsListView.drafts) — Bộ test Phân hoạch
from types import SimpleNamespace

from pretalx.cfp.views import user as user_views
from pretalx.cfp.views.user import SubmissionsListView
from pretalx.submission.models import SubmissionStates


def _stub_submission(monkeypatch, items):
    recorded = {}

    class _QS:
        def with_cfp_page_data(self):
            return items

    def _filter(**kwargs):
        recorded["filter"] = kwargs
        return _QS()

    monkeypatch.setattr(
        user_views,
        "Submission",
        SimpleNamespace(all_objects=SimpleNamespace(filter=_filter)),
    )
    return recorded


def test_V2_229_BB_01(monkeypatch):
    recorded = _stub_submission(monkeypatch, [])
    event, user = object(), object()
    view = SubmissionsListView.__new__(SubmissionsListView)
    view.request = SimpleNamespace(event=event, user=user)

    res = view.drafts

    assert res == []
    assert recorded["filter"] == {
        "event": event,
        "speakers__user": user,
        "state": SubmissionStates.DRAFT,
    }


def test_V2_229_BB_02(monkeypatch):
    d1, d2 = SimpleNamespace(event=None), SimpleNamespace(event=None)
    _stub_submission(monkeypatch, [d1, d2])
    event, user = object(), object()
    view = SubmissionsListView.__new__(SubmissionsListView)
    view.request = SimpleNamespace(event=event, user=user)

    res = view.drafts

    assert res == [d1, d2]
    assert d1.event is event
    assert d2.event is event
