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


def test_profile_picture_field_clean_non_dict_and_unknown_action():
    field = ProfilePictureField(required=False)
    assert field.clean("not-a-dict") is None
    assert field.clean({"action": "unknown"}) is None


def test_profile_picture_field_clean_keep_and_remove_branches():
    optional_field = ProfilePictureField(required=False, current_picture=None)
    assert optional_field.clean({"action": "keep"}) is None
    assert optional_field.clean({"action": "remove"}) is False

    required_no_pic = ProfilePictureField(required=True, current_picture=None)
    with pytest.raises(ValidationError) as exc_keep:
        required_no_pic.clean({"action": "keep"})
    assert exc_keep.value.code == "required"

    with pytest.raises(ValidationError) as exc_remove:
        required_no_pic.clean({"action": "remove"})
    assert exc_remove.value.code == "required"

    required_with_pic = ProfilePictureField(
        required=True, current_picture=SimpleNamespace(pk=1)
    )
    assert required_with_pic.clean({"action": "keep"}) is None


def test_profile_picture_field_clean_select_branches(monkeypatch):
    user = SimpleNamespace(pk=7)
    upload_only_field = ProfilePictureField(user=user, upload_only=True)
    with pytest.raises(ValidationError) as exc_upload_only:
        upload_only_field.clean({"action": "select_1"})
    assert exc_upload_only.value.code == "invalid"

    field = ProfilePictureField(user=user, upload_only=False)
    with pytest.raises(ValidationError) as exc_bad_pk:
        field.clean({"action": "select_abc"})
    assert exc_bad_pk.value.code == "invalid"

    class _DoesNotExist(Exception):
        pass

    selected_pic = SimpleNamespace(pk=12)

    def fake_get(*, pk, user):
        if pk == 99:
            raise _DoesNotExist()
        return selected_pic

    monkeypatch.setattr(
        common_fields,
        "ProfilePicture",
        SimpleNamespace(
            DoesNotExist=_DoesNotExist,
            objects=SimpleNamespace(get=fake_get),
        ),
    )

    with pytest.raises(ValidationError) as exc_missing:
        field.clean({"action": "select_99"})
    assert exc_missing.value.code == "invalid"

    assert field.clean({"action": "select_12"}) is selected_pic


def test_profile_picture_field_clean_upload_branches(monkeypatch):
    field = ProfilePictureField(required=False)

    with pytest.raises(ValidationError) as exc_no_file:
        field.clean({"action": "upload", "file": None})
    assert exc_no_file.value.code == "required"

    bad_type = SimpleUploadedFile("doc.txt", b"hello", content_type="text/plain")
    with pytest.raises(ValidationError) as exc_bad_type:
        field.clean({"action": "upload", "file": bad_type})
    assert exc_bad_type.value.code == "invalid"

    monkeypatch.setattr(field, "MAX_SIZE", 4)
    too_big = SimpleUploadedFile("big.png", b"12345", content_type="image/png")
    with pytest.raises(ValidationError) as exc_big:
        field.clean({"action": "upload", "file": too_big})
    assert exc_big.value.code == "invalid"

    validated = []
    monkeypatch.setattr(common_fields, "validate_image", lambda f: validated.append(f))
    monkeypatch.setattr(field, "MAX_SIZE", 1024)
    good_file = SimpleUploadedFile("ok.png", b"1234", content_type="image/png")
    assert field.clean({"action": "upload", "file": good_file}) is good_file
    assert validated == [good_file]


def test_datetime_field_to_python_branches():
    field = DateTimeField(required=False)
    assert field.to_python(None) is None

    valid_dt = dt.datetime(2025, 5, 1, 12, 0, tzinfo=dt.UTC)
    assert field.to_python("2025-05-01T12:00:00Z") == valid_dt

    overflow_dt = dt.datetime(9999, 12, 31, 23, 59, 59, tzinfo=dt.timezone(dt.timedelta(hours=-5)))
    with pytest.raises(ValidationError) as exc:
        field.to_python(overflow_dt)
    assert exc.value.code == "invalid"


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
