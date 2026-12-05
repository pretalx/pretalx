# U113 (SubmissionSerializer.get_resources) — Bộ test Phân hoạch
import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from pretalx.api.serializers.submission import SubmissionSerializer
from pretalx.submission.models import Resource
from tests.factories import EventFactory, SubmissionFactory, TagFactory
from tests.utils import make_api_request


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
