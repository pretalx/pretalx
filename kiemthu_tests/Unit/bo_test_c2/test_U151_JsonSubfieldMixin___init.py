# U151 (JsonSubfieldMixin.__init__) — Bộ test Hộp trắng (C2)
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


def test_json_subfield_mixin_init_with_obj_kwarg_and_mixed_initial():
    instance = _make_json_instance(payload={"a": "saved-a"})
    form = _DummyJsonForm(obj=instance)

    assert form.instance is instance
    assert form.fields["a"].initial == "saved-a"
    assert form.fields["b"].initial == "default-b"


def test_json_subfield_mixin_init_with_self_obj_and_none_payload():
    instance = _make_json_instance(payload=None, default_payload={"a": "def-a", "b": "def-b"})

    class _ObjAttrBaseForm(forms.Form):
        a = forms.CharField(required=False)
        b = forms.CharField(required=False)

        def __init__(self, *args, **kwargs):
            self.obj = instance
            super().__init__(*args, **kwargs)

    class _ObjAttrJsonForm(JsonSubfieldMixin, _ObjAttrBaseForm):
        class Meta:
            json_fields = {"a": "payload", "b": "payload"}

    form = _ObjAttrJsonForm()
    assert form.instance is instance
    assert form.fields["a"].initial == "def-a"
    assert form.fields["b"].initial == "def-b"


def test_json_subfield_mixin_init_with_existing_instance_and_no_obj():
    instance = _make_json_instance(payload={"a": "existing-a", "b": "existing-b"})

    class _InstanceAttrBaseForm(forms.Form):
        a = forms.CharField(required=False)
        b = forms.CharField(required=False)

        def __init__(self, *args, **kwargs):
            self.instance = instance
            super().__init__(*args, **kwargs)

    class _InstanceAttrJsonForm(JsonSubfieldMixin, _InstanceAttrBaseForm):
        class Meta:
            json_fields = {"a": "payload", "b": "payload"}

    form = _InstanceAttrJsonForm()
    assert form.instance is instance
    assert form.fields["a"].initial == "existing-a"

    class _EmptyMetaJsonForm(JsonSubfieldMixin, forms.Form):
        class Meta:
            json_fields = {}

    empty_form = _EmptyMetaJsonForm()
    assert not hasattr(empty_form, "instance")
