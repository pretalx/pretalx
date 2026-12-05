# U180 (SubmissionSerializer.get_tags) — Bộ test Biên & Cận biên


import pytest


from django.core.files.uploadedfile import SimpleUploadedFile


from pretalx.api.serializers.submission import SubmissionSerializer


from pretalx.submission.models import Resource


from tests.factories import EventFactory, SubmissionFactory, TagFactory


from tests.utils import make_api_request


@pytest.mark.django_db
def test_U180_BB_04():
    sub = SubmissionFactory()
    assert SubmissionSerializer(context={}).get_tags(sub) == []


@pytest.mark.django_db
def test_U180_BB_05():
    event = EventFactory()
    sub = SubmissionFactory(event=event)
    t1 = TagFactory(event=event, is_public=True)
    sub.tags.add(t1)
    assert SubmissionSerializer(context={}).get_tags(sub) == [t1.pk]
