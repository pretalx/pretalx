# U222 (validate_resource_link_xor_file) — Bộ test Hộp trắng (C2)
import pytest
from django.core.exceptions import ValidationError
from pretalx.submission.validators.resource import validate_resource_link_xor_file


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("link", "resource"),
    (
        ("https://example.com/slides.pdf", None),
        (None, "slides.pdf"),
    ),
)
def test_validate_resource_link_xor_file_valid(link, resource):
    validate_resource_link_xor_file(link=link, resource=resource)


@pytest.mark.parametrize(
    ("link", "resource", "expected_fragment"),
    (
        ("https://example.com/slides.pdf", "slides.pdf", "cannot do both"),
        (None, None, "provide a link or upload a file"),
        ("", None, "provide a link or upload a file"),
    ),
)
def test_validate_resource_link_xor_file_invalid(link, resource, expected_fragment):
    with pytest.raises(ValidationError) as exc_info:
        validate_resource_link_xor_file(link=link, resource=resource)

    assert expected_fragment in str(exc_info.value)
