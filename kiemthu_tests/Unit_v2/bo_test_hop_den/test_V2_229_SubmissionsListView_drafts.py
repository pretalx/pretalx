"""V2-229 (SubmissionsListView.drafts) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): Danh sách bản nháp trả về từ truy vấn
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.request.event & self.request.user, `self.request.event` & `self.request.user`
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from pretalx.cfp.views import user as user_views
from pretalx.cfp.views.user import SubmissionsListView
from pretalx.submission.models import SubmissionStates

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _stub_submission_bva(monkeypatch, items):
    class _QS:
        def with_cfp_page_data(self):
            return items

    monkeypatch.setattr(
        user_views,
        "Submission",
        SimpleNamespace(all_objects=SimpleNamespace(filter=lambda **kw: _QS())),
    )

def test_V2_229_BB_03(monkeypatch):
    _stub_submission_bva(monkeypatch, [])
    event = object()
    view = SubmissionsListView.__new__(SubmissionsListView)
    view.request = SimpleNamespace(event=event, user=object())

    assert view.drafts == []

def test_V2_229_BB_04(monkeypatch):
    d1 = SimpleNamespace(event=None)
    _stub_submission_bva(monkeypatch, [d1])
    event = object()
    view = SubmissionsListView.__new__(SubmissionsListView)
    view.request = SimpleNamespace(event=event, user=object())

    res = view.drafts
    assert res == [d1]
    assert d1.event is event

def test_V2_229_BB_05(monkeypatch):
    d1, d2 = SimpleNamespace(event=None), SimpleNamespace(event=None)
    _stub_submission_bva(monkeypatch, [d1, d2])
    event = object()
    view = SubmissionsListView.__new__(SubmissionsListView)
    view.request = SimpleNamespace(event=event, user=object())

    res = view.drafts
    assert res == [d1, d2]
    assert d1.event is event
    assert d2.event is event
