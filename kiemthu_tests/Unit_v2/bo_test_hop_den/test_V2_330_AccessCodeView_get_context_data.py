"""V2-330 (AccessCodeView.get_context_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): số bài nộp khác nháp dùng access code
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.action, trạng thái bài nộp (state)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.orga.views.cfp import AccessCodeView

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===


class _FakeSubmission:
    def __init__(self, pk, state):
        self.pk = pk
        self.state = state


class _FakeSubmissionQuerySet:
    def __init__(self, items):
        self._items = list(items)

    def all(self):
        return self

    def exclude(self, **kwargs):
        state = kwargs.get("state")
        if state is not None:
            return _FakeSubmissionQuerySet([s for s in self._items if s.state != state])
        return self

    def with_sorted_speakers(self):
        return list(self._items)

    def __iter__(self):
        return iter(self._items)


def _base_with_method(cls, method_name):
    return next(base for base in cls.__mro__[1:] if method_name in base.__dict__)


def _ac_ctx(monkeypatch, action, submissions=()):
    monkeypatch.setattr(
        _base_with_method(AccessCodeView, "get_context_data"),
        "get_context_data",
        lambda self, **kwargs: {},
    )
    view = AccessCodeView()
    view.action = action
    view.object = SimpleNamespace(
        submissions=SimpleNamespace(all=lambda: _FakeSubmissionQuerySet(submissions))
    )
    return view.get_context_data()


def test_V2_330_BB_01(monkeypatch):
    s1 = _FakeSubmission(pk=1, state="submitted")
    s3 = _FakeSubmission(pk=3, state="submitted")
    ctx = _ac_ctx(monkeypatch, "update", [s1, s3])
    assert {s1, s3} <= set(ctx["submissions"])


def test_V2_330_BB_02(monkeypatch):
    s2 = _FakeSubmission(pk=2, state="draft")
    ctx = _ac_ctx(monkeypatch, "update", [s2])
    assert "submissions" in ctx and list(ctx["submissions"]) == []


def test_V2_330_BB_03(monkeypatch):
    assert "submissions" not in _ac_ctx(monkeypatch, "list")


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


def test_V2_330_BB_04(monkeypatch):
    assert list(_ac_ctx(monkeypatch, "update", [])["submissions"]) == []


def test_V2_330_BB_05(monkeypatch):
    s1 = _FakeSubmission(pk=1, state="submitted")
    assert list(_ac_ctx(monkeypatch, "update", [s1])["submissions"]) == [s1]
