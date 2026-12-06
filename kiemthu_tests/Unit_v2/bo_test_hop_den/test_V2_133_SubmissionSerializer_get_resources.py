"""V2-133 (SubmissionSerializer.get_resources) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): số tài nguyên của bài nộp (obj.resources)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): context['public_resources'], resource.url, resource.is_public, resource.link, expand 'resources'
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from rest_framework.request import Request
from rest_framework.test import APIRequestFactory
from pretalx.api.serializers.submission import SubmissionSerializer


_api_rf = APIRequestFactory()


def _make_submission(resources):
    return SimpleNamespace(
        resources=SimpleNamespace(all=lambda: list(resources)),
    )


def _make_resource(*, pk, link=None, url="", is_public=True, description=""):
    return SimpleNamespace(
        id=pk,
        pk=pk,
        link=link,
        url=url,
        is_public=is_public,
        description=description,
    )


# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def test_V2_133_BB_01():
    r1 = _make_resource(pk=1, link="https://b.org", url="https://b.org", is_public=True)
    r2 = _make_resource(pk=2, link="https://a.org", url="https://a.org", is_public=True)
    sub = _make_submission([r1, r2])
    assert SubmissionSerializer(context={}).get_resources(sub) == [r2.pk, r1.pk]


def test_V2_133_BB_02():
    r5 = _make_resource(
        pk=5,
        link=None,
        url="/media/slides.pdf",
        is_public=True,
    )
    sub = _make_submission([r5])
    req = Request(_api_rf.get("/?expand=resources"))
    res = SubmissionSerializer(
        context={"request": req, "public_resources": True}
    ).get_resources(sub)
    assert len(res) == 1 and res[0]["id"] == r5.pk


def test_V2_133_BB_03():
    r3 = _make_resource(pk=3, link="https://c.org", url="https://c.org", is_public=False)
    sub = _make_submission([r3])
    assert SubmissionSerializer(context={"public_resources": False}).get_resources(sub) == [r3.pk]


def test_V2_133_BB_04():
    r4 = _make_resource(pk=4, link="", url="", is_public=True)
    sub = _make_submission([r4])
    assert SubmissionSerializer(context={}).get_resources(sub) == []


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_133_BB_05():
    sub = _make_submission([])
    assert SubmissionSerializer(context={}).get_resources(sub) == []


def test_V2_133_BB_06():
    r1 = _make_resource(pk=1, link="https://b.org", url="https://b.org", is_public=True)
    sub = _make_submission([r1])
    assert SubmissionSerializer(context={}).get_resources(sub) == [r1.pk]


def test_V2_133_BB_07():
    r1 = _make_resource(pk=1, link="https://b.org", url="https://b.org", is_public=True)
    r2 = _make_resource(pk=2, link="https://a.org", url="https://a.org", is_public=True)
    sub = _make_submission([r1, r2])
    assert SubmissionSerializer(context={}).get_resources(sub) == [r2.pk, r1.pk]
