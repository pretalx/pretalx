# U269 (CssField.has_changed) — Bộ test Hộp trắng (C2)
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
    ("disabled", "initial", "data", "expected"),
    (
        (True, None, [None, "changed {}"], False),
        (False, None, [SimpleUploadedFile("a.css", b"x"), ""], True),
        (False, None, [None, "other {}"], True),
        (False, None, [None, ""], False),
    ),
)
def test_css_field_has_changed_branches(disabled, initial, data, expected):
    field = CssField(required=False, disabled=disabled)
    assert field.has_changed(initial, data) is expected
