# U180 (SubmissionSerializer.get_tags) — Bộ test Biên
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
