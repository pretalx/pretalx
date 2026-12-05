# U325 (CssField.clean) — Bộ test Hộp trắng (C2)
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


def test_css_field_clean_runs_tail_validation_only_when_empty(monkeypatch):
    field = CssField(required=False)
    validate_calls = []
    run_calls = []
    monkeypatch.setattr(field, "validate", lambda val: validate_calls.append(val))
    monkeypatch.setattr(field, "run_validators", lambda val: run_calls.append(val))

    result_empty = field.clean([])
    assert result_empty is None
    assert validate_calls == [None]
    assert run_calls == [None]

    validate_calls.clear()
    run_calls.clear()
    result_text = field.clean([None, "body { color: red; }"])
    assert result_text is not None
    # super().clean() already validates non-empty values; tail must not run again
    assert len(validate_calls) == 1
    assert len(run_calls) == 1
