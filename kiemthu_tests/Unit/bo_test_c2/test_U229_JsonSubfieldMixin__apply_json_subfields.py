# U229 (JsonSubfieldMixin._apply_json_subfields) — Bộ test Hộp trắng (C2)
import logging
from types import SimpleNamespace
import pytest
from django import forms
from django.core.files import File
from django.core.files.uploadedfile import SimpleUploadedFile
from pretalx.common.forms import mixins as common_mixins
from pretalx.common.forms.mixins import HierarkeyMixin, JsonSubfieldMixin


pytestmark = pytest.mark.unit

def _make_json_instance(payload=None, default_payload=None):
    default_fn = lambda: dict(default_payload or {"a": "default-a", "b": "default-b"})
    meta = SimpleNamespace(
        get_field=lambda path: SimpleNamespace(default=default_fn)
    )
    return SimpleNamespace(payload=payload, _meta=meta)

class _DummyBaseForm(forms.Form):
    a = forms.CharField(required=False)
    b = forms.CharField(required=False)

class _DummyJsonForm(JsonSubfieldMixin, _DummyBaseForm):
    class Meta:
        json_fields = {"a": "payload", "b": "payload"}

class _FakeSettings:
    def __init__(self, initial_data=None):
        self.data = dict(initial_data or {})
        self.set_calls = []
        self.deleted_keys = []

    def freeze(self):
        return dict(self.data)

    def get(self, key, as_type=None):
        return self.data.get(key)

    def set(self, key, value):
        self.data[key] = value
        self.set_calls.append((key, value))

    def __delitem__(self, key):
        self.deleted_keys.append(key)
        self.data.pop(key, None)

class _DummyHierarkeyBase:
    def __init__(self, *args, **kwargs):
        self.super_saved = False
        self.fields = kwargs.pop("fields", {})
        self.cleaned_data = kwargs.pop("cleaned_data", {})

    def save(self, *args, **kwargs):
        self.super_saved = True

class _DummyHierarkeyForm(HierarkeyMixin, _DummyHierarkeyBase):
    class Meta:
        hierarkey_fields = (
            "upload_replace",
            "upload_err",
            "upload_fresh",
            "unchanged_file",
            "delete_ok",
            "delete_err",
            "delete_missing",
            "none_val",
            "changed_str",
            "same_str",
        )


def test_json_subfield_mixin_apply_json_subfields():
    instance = _make_json_instance(payload=None)
    form = _DummyJsonForm(obj=instance)
    form.cleaned_data = {"a": "new-a"}  # 'b' intentionally omitted

    touched = form._apply_json_subfields()

    assert touched == {"payload"}
    assert instance.payload == {"a": "new-a"}
