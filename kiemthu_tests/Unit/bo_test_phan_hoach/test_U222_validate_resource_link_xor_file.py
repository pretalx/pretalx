# U222 (validate_resource_link_xor_file) — Bộ test Phân hoạch
import pytest
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from pretalx.submission.validators.resource import validate_resource_link_xor_file
from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


FILE = SimpleUploadedFile("slides.pdf", b"x")


@pytest.mark.parametrize(
    "link, resource",
    [("https://x.org", None), ("", FILE)],
    ids=["U222-BB-01", "U222-BB-02"],
)
def test_link_xor_file_ok(link, resource):
    validate_resource_link_xor_file(link=link, resource=resource)


@pytest.mark.parametrize(
    "link, resource, message",
    [
        ("https://x.org", FILE, "Please either provide a link or upload a file, you cannot do both!"),
        (None, None, "Please provide a link or upload a file!"),
    ],
    ids=["U222-BB-03", "U222-BB-04"],
)
def test_link_xor_file_error(link, resource, message):
    with pytest.raises(ValidationError) as exc:
        validate_resource_link_xor_file(link=link, resource=resource)
    assert exc.value.messages == [message]
