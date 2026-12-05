# U070 (HierarkeyMixin.save) — Bộ test Hộp trắng (C2)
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


def test_hierarkey_mixin_save_covers_all_branches(monkeypatch, caplog):
    settings = _FakeSettings(
        {
            "upload_replace": File(None, name="old_ok.png"),
            "upload_err": File(None, name="old_err.png"),
            "delete_ok": File(None, name="del_ok.png"),
            "delete_err": File(None, name="del_err.png"),
            "none_val": "something",
            "changed_str": "old",
            "same_str": "same",
        }
    )
    obj = SimpleNamespace(
        settings=settings,
        pk=10,
        _meta=SimpleNamespace(model_name="event"),
    )

    deleted_paths = []

    def fake_delete(name):
        deleted_paths.append(name)
        if "err" in name:
            raise OSError("cannot delete")

    saved_files = []

    def fake_save(path, content):
        saved_files.append(path)
        return f"stored/{path}"

    monkeypatch.setattr(
        common_mixins,
        "default_storage",
        SimpleNamespace(delete=fake_delete, save=fake_save),
    )

    upload_replace = SimpleUploadedFile("r.png", b"1")
    upload_err = SimpleUploadedFile("e.png", b"2")
    upload_fresh = SimpleUploadedFile("f.png", b"3")
    unchanged = File(None, name="keep.png")

    form = _DummyHierarkeyForm(
        obj=obj,
        initial={},
        fields={
            "upload_replace": forms.FileField(),
            "upload_err": forms.FileField(),
            "upload_fresh": forms.FileField(),
            "unchanged_file": forms.FileField(),
            "delete_ok": forms.FileField(),
            "delete_err": forms.FileField(),
            "delete_missing": forms.FileField(),
            "none_val": forms.CharField(),
            "changed_str": forms.CharField(),
            "same_str": forms.CharField(),
        },
        cleaned_data={
            "upload_replace": upload_replace,
            "upload_err": upload_err,
            "upload_fresh": upload_fresh,
            "unchanged_file": unchanged,
            "delete_ok": False,
            "delete_err": False,
            "delete_missing": False,
            "none_val": None,
            "changed_str": "new",
            "same_str": "same",
        },
    )

    with caplog.at_level(logging.ERROR):
        form.save()

    assert form.super_saved is True
    assert deleted_paths == ["old_ok.png", "old_err.png", "del_ok.png", "del_err.png"]
    assert len(saved_files) == 3
    assert upload_replace._name.startswith("stored/")
    assert ("changed_str", "new") in settings.set_calls
    assert all(key != "same_str" for key, _ in settings.set_calls)
    assert set(settings.deleted_keys) == {
        "delete_ok",
        "delete_err",
        "delete_missing",
        "none_val",
    }
    assert "Deleting file old_err.png failed." in caplog.text
    assert "Deleting file del_err.png failed." in caplog.text
