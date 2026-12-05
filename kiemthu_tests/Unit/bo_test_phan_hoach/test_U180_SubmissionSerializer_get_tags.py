# U180 (SubmissionSerializer.get_tags) — Bộ test Phân hoạch
import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from pretalx.api.serializers.submission import SubmissionSerializer
from pretalx.submission.models import Resource
from tests.factories import EventFactory, SubmissionFactory, TagFactory
from tests.utils import make_api_request


@pytest.mark.django_db
def test_U180_BB_01():
    event = EventFactory()
    sub = SubmissionFactory(event=event)
    t1 = TagFactory(event=event, is_public=True)
    sub.tags.add(t1)
    assert SubmissionSerializer(context={}).get_tags(sub) == [t1.pk]


@pytest.mark.django_db
def test_U180_BB_02():
    event = EventFactory()
    sub = SubmissionFactory(event=event)
    t2 = TagFactory(event=event, is_public=False)
    sub.tags.add(t2)
    assert SubmissionSerializer(context={"public_tags": True}).get_tags(sub) == []


@pytest.mark.django_db
def test_U180_BB_03():
    event = EventFactory()
    sub = SubmissionFactory(event=event)
    t2 = TagFactory(event=event, is_public=False)
    sub.tags.add(t2)
    req = make_api_request(event=event, path="/?expand=tags")
    res = SubmissionSerializer(context={"request": req, "public_tags": False}).get_tags(sub)
    assert len(res) == 1 and res[0]["id"] == t2.pk and res[0]["tag"] == t2.tag
