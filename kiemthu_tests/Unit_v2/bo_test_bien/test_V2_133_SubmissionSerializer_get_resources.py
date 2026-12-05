"""V2-133 (SubmissionSerializer.get_resources) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: resource.link (khóa sắp xếp) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U113 (SubmissionSerializer.get_resources) — Bộ test Biên & Cận biên


import pytest


from django.core.files.uploadedfile import SimpleUploadedFile


from pretalx.api.serializers.submission import SubmissionSerializer


from pretalx.submission.models import Resource


from tests.factories import EventFactory, SubmissionFactory, TagFactory


from tests.utils import make_api_request


@pytest.mark.django_db
def test_U113_BB_05():
    sub = SubmissionFactory()
    assert SubmissionSerializer(context={}).get_resources(sub) == []


@pytest.mark.django_db
def test_U113_BB_06():
    sub = SubmissionFactory()
    r1 = Resource.objects.create(submission=sub, link="https://b.org", is_public=True)
    assert SubmissionSerializer(context={}).get_resources(sub) == [r1.pk]
