"""V2-133 (SubmissionSerializer.get_resources) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): số tài nguyên của bài nộp (obj.resources)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): context['public_resources'], resource.url, resource.is_public, resource.link, expand 'resources'
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from pretalx.api.serializers.submission import SubmissionSerializer
from pretalx.submission.models import Resource
from tests.factories import EventFactory, SubmissionFactory, TagFactory
from tests.utils import make_api_request

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

@pytest.mark.django_db
def test_U113_BB_01():
    sub = SubmissionFactory()
    r1 = Resource.objects.create(submission=sub, link="https://b.org", is_public=True)
    r2 = Resource.objects.create(submission=sub, link="https://a.org", is_public=True)
    assert SubmissionSerializer(context={}).get_resources(sub) == [r2.pk, r1.pk]

@pytest.mark.django_db
def test_U113_BB_02():
    sub = SubmissionFactory()
    r5 = Resource.objects.create(
        submission=sub,
        link=None,
        resource=SimpleUploadedFile("slides.pdf", b"pdf"),
        is_public=True,
    )
    req = make_api_request(event=sub.event, path="/?expand=resources")
    res = SubmissionSerializer(
        context={"request": req, "public_resources": True}
    ).get_resources(sub)
    assert len(res) == 1 and res[0]["id"] == r5.pk

@pytest.mark.django_db
def test_U113_BB_03():
    sub = SubmissionFactory()
    r3 = Resource.objects.create(submission=sub, link="https://c.org", is_public=False)
    assert SubmissionSerializer(context={"public_resources": False}).get_resources(sub) == [r3.pk]

@pytest.mark.django_db
def test_U113_BB_04():
    sub = SubmissionFactory()
    Resource.objects.create(submission=sub, link="", is_public=True)
    assert SubmissionSerializer(context={}).get_resources(sub) == []

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.django_db
def test_U113_BB_05():
    sub = SubmissionFactory()
    assert SubmissionSerializer(context={}).get_resources(sub) == []

@pytest.mark.django_db
def test_U113_BB_06():
    sub = SubmissionFactory()
    r1 = Resource.objects.create(submission=sub, link="https://b.org", is_public=True)
    assert SubmissionSerializer(context={}).get_resources(sub) == [r1.pk]

@pytest.mark.django_db
def test_U113_BB_07():
    sub = SubmissionFactory()
    r1 = Resource.objects.create(submission=sub, link="https://b.org", is_public=True)
    r2 = Resource.objects.create(submission=sub, link="https://a.org", is_public=True)
    assert SubmissionSerializer(context={}).get_resources(sub) == [r2.pk, r1.pk]
