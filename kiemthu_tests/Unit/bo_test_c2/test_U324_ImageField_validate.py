# U324 (ImageField.validate) — Bộ test Hộp trắng (C2)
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


def test_image_field_validate_calls_validate_image_only_for_uploaded_file(monkeypatch):
    calls = []
    monkeypatch.setattr(common_fields, "validate_image", lambda val: calls.append(val))

    field = ImageField(required=False)
    field.validate(None)
    assert calls == []

    uploaded = SimpleUploadedFile("avatar.png", b"png-bytes", content_type="image/png")
    field.validate(uploaded)
    assert calls == [uploaded]
