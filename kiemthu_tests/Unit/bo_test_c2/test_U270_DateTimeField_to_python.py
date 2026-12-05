# U270 (DateTimeField.to_python) — Bộ test Hộp trắng (C2)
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


def test_datetime_field_to_python_branches():
    field = DateTimeField(required=False)
    assert field.to_python(None) is None

    valid_dt = dt.datetime(2025, 5, 1, 12, 0, tzinfo=dt.UTC)
    assert field.to_python("2025-05-01T12:00:00Z") == valid_dt

    overflow_dt = dt.datetime(9999, 12, 31, 23, 59, 59, tzinfo=dt.timezone(dt.timedelta(hours=-5)))
    with pytest.raises(ValidationError) as exc:
        field.to_python(overflow_dt)
    assert exc.value.code == "invalid"
