# U228 (AvailabilitiesField._parse_availabilities_json) — Bộ test Hộp trắng (C2)
import datetime as dt
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from pretalx.common.forms import fields as common_fields
from pretalx.common.forms.fields import (
    AvailabilitiesField,
    CssField,
    DateTimeField,
    ImageField,
    ProfilePictureField,
)


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("raw_json", "expected_code"),
    (
        ("{not-json", "invalid_json"),
        ("[1, 2, 3]", "invalid_format"),
        ('{"availabilities": "not-a-list"}', "invalid_format"),
    ),
)
def test_availabilities_field_parse_availabilities_json_errors(raw_json, expected_code):
    field = AvailabilitiesField(required=False)
    with pytest.raises(ValidationError) as exc:
        field._parse_availabilities_json(raw_json)
    assert exc.value.code == expected_code


def test_availabilities_field_parse_availabilities_json_valid():
    field = AvailabilitiesField(required=False)
    result = field._parse_availabilities_json('{"availabilities": [{"start": "2025-01-01"}]}')
    assert result == [{"start": "2025-01-01"}]
