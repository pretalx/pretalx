"""V2-229 (SubmissionsListView.drafts) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: Danh sách bản nháp trả về từ truy vấn (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-229 (SubmissionsListView.drafts) — Bộ test Giá trị biên & Cận biên (BVA)
from types import SimpleNamespace

from pretalx.cfp.views import user as user_views
from pretalx.cfp.views.user import SubmissionsListView


def _stub_submission(monkeypatch, items):
    class _QS:
        def with_cfp_page_data(self):
            return items

    monkeypatch.setattr(
        user_views,
        "Submission",
        SimpleNamespace(all_objects=SimpleNamespace(filter=lambda **kw: _QS())),
    )


def test_V2_229_BB_03(monkeypatch):
    _stub_submission(monkeypatch, [])
    event = object()
    view = SubmissionsListView.__new__(SubmissionsListView)
    view.request = SimpleNamespace(event=event, user=object())

    assert view.drafts == []


def test_V2_229_BB_04(monkeypatch):
    d1 = SimpleNamespace(event=None)
    _stub_submission(monkeypatch, [d1])
    event = object()
    view = SubmissionsListView.__new__(SubmissionsListView)
    view.request = SimpleNamespace(event=event, user=object())

    res = view.drafts
    assert res == [d1]
    assert d1.event is event


def test_V2_229_BB_05(monkeypatch):
    d1, d2 = SimpleNamespace(event=None), SimpleNamespace(event=None)
    _stub_submission(monkeypatch, [d1, d2])
    event = object()
    view = SubmissionsListView.__new__(SubmissionsListView)
    view.request = SimpleNamespace(event=event, user=object())

    res = view.drafts
    assert res == [d1, d2]
    assert d1.event is event
    assert d2.event is event
