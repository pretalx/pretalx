"""V2-193 (search_speakers) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): query, prefix, include_email, or_q
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from django.db.models import Q

from pretalx.submission.domain.queries import submission as sub_queries

from pretalx.submission.domain.queries.submission import search_speakers

class _StubQuerySet:
    def __init__(self):
        self.aliases = None
        self.filter_arg = None
        self.result = object()

    def alias(self, **kwargs):
        self.aliases = kwargs
        return self

    def filter(self, q):
        self.filter_arg = q
        return self.result

def test_V2_193_BB_01(monkeypatch):
    monkeypatch.setattr(sub_queries, "speaker_name_expression", lambda p: f"NAME({p})")
    monkeypatch.setattr(sub_queries, "speaker_email_expression", lambda p: f"EMAIL({p})")
    qs = _StubQuerySet()

    res = search_speakers(qs, "alice")

    assert res is qs.result
    assert qs.aliases == {
        "search_speaker_name": "NAME()",
        "search_speaker_email": "EMAIL()",
    }
    expected = Q(search_speaker_name__icontains="alice") | Q(
        search_speaker_email__icontains="alice"
    )
    assert qs.filter_arg == expected

def test_V2_193_BB_02(monkeypatch):
    monkeypatch.setattr(sub_queries, "speaker_name_expression", lambda p: f"NAME({p})")
    email_called = False

    def _fail_email(p):
        nonlocal email_called
        email_called = True
        return f"EMAIL({p})"

    monkeypatch.setattr(sub_queries, "speaker_email_expression", _fail_email)
    qs = _StubQuerySet()

    res = search_speakers(qs, "bob", include_email=False)

    assert res is qs.result
    assert not email_called
    assert qs.aliases == {"search_speaker_name": "NAME()"}
    assert qs.filter_arg == Q(search_speaker_name__icontains="bob")

def test_V2_193_BB_03(monkeypatch):
    monkeypatch.setattr(sub_queries, "speaker_name_expression", lambda p: f"NAME({p})")
    monkeypatch.setattr(sub_queries, "speaker_email_expression", lambda p: f"EMAIL({p})")
    qs = _StubQuerySet()
    base_q = Q(code__icontains="carol")

    res = search_speakers(
        qs, "carol", prefix="speakers__", include_email=True, or_q=base_q
    )

    assert res is qs.result
    assert qs.aliases == {
        "search_speaker_name": "NAME(speakers__)",
        "search_speaker_email": "EMAIL(speakers__)",
    }
    expected = (
        Q(code__icontains="carol")
        | Q(search_speaker_name__icontains="carol")
        | Q(search_speaker_email__icontains="carol")
    )
    assert qs.filter_arg == expected

def test_V2_193_BB_04(monkeypatch):
    monkeypatch.setattr(sub_queries, "speaker_name_expression", lambda p: f"NAME({p})")
    qs = _StubQuerySet()
    base_q = Q(title__icontains="x")

    res = search_speakers(
        qs, "", prefix="user__", include_email=False, or_q=base_q
    )

    assert res is qs.result
    assert qs.aliases == {"search_speaker_name": "NAME(user__)"}
    expected = Q(title__icontains="x") | Q(search_speaker_name__icontains="")
    assert qs.filter_arg == expected
