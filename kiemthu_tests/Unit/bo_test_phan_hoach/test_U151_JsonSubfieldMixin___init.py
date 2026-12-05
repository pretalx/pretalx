# U151 (JsonSubfieldMixin.__init__) — Bộ test Phân hoạch
from io import BytesIO
from types import SimpleNamespace
import pytest
from django import forms
from django.core.files import File
from django.core.files.uploadedfile import SimpleUploadedFile
from pretalx.common.forms.mixins import HierarkeyMixin, JsonSubfieldMixin
from pretalx.event.models import Event
from tests.factories import EventFactory


def _make_json_model_form(json_fields_map, field_names):
    class _Form(JsonSubfieldMixin, forms.ModelForm):
        class Meta:
            model = Event
            fields = ()
            json_fields = json_fields_map

    for name in field_names:
        _Form.base_fields[name] = forms.BooleanField(required=False)
    return _Form

def _make_json_plain_form(json_fields_map, field_names, preset_obj=None):
    class _Form(JsonSubfieldMixin, forms.Form):
        class Meta:
            json_fields = json_fields_map

        def __init__(self, *args, **kwargs):
            if preset_obj is not None:
                self.obj = preset_obj
            super().__init__(*args, **kwargs)

    for name in field_names:
        _Form.base_fields[name] = forms.BooleanField(required=False)
    return _Form

def _make_apply_form(json_fields_map, instance, cleaned_data):
    class _Form(JsonSubfieldMixin, forms.Form):
        class Meta:
            json_fields = json_fields_map

    form = object.__new__(_Form)
    form.instance = instance
    form.cleaned_data = cleaned_data
    return form

def _make_hierarkey_form(hierarkey_fields_list, form_fields):
    class _Base(forms.Form):
        def save(self, *args, **kwargs):
            pass

    class _Form(HierarkeyMixin, _Base):
        class Meta:
            hierarkey_fields = hierarkey_fields_list

    for fname, field in form_fields.items():
        _Form.base_fields[fname] = field
    return _Form


@pytest.mark.django_db
def test_U151_BB_01():
    event = EventFactory(feature_flags={"show_widget_if_not_public": True})
    Form = _make_json_model_form({"show_widget_if_not_public": "feature_flags"}, ["show_widget_if_not_public"])
    form = Form(instance=event)
    assert form.fields["show_widget_if_not_public"].initial is True


@pytest.mark.django_db
def test_U151_BB_02():
    event = EventFactory(feature_flags={})
    Form = _make_json_plain_form({"show_widget_if_not_public": "feature_flags"}, ["show_widget_if_not_public"])
    form = Form(obj=event)
    assert form.instance is event
    assert form.fields["show_widget_if_not_public"].initial is False


@pytest.mark.django_db
def test_U151_BB_03():
    event = EventFactory()
    event.feature_flags = None
    Form = _make_json_plain_form(
        {"show_widget_if_not_public": "feature_flags"},
        ["show_widget_if_not_public"],
        preset_obj=event,
    )
    form = Form()
    assert form.instance is form.obj
    assert form.fields["show_widget_if_not_public"].initial is False


@pytest.mark.xfail(reason="NGHI LỖI: không báo lỗi cấu hình rõ ràng khi thiếu instance/obj", strict=True)
def test_U151_BB_04():
    Form = _make_json_plain_form({"show_x": "feature_flags"}, ["show_x"])
    with pytest.raises(ValueError):
        Form()
