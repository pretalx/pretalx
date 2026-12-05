"""V2-017 (HierarkeyMixin.save) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Input [self] → value = cleaned_data[name], file cũ trong settings, default_storage.delete, Input [self] → field có trong self.fields
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
def test_U070_BB_01(mocker):
    event = EventFactory()
    event.settings.set("logo", File(BytesIO(b"old"), name="old.png"))
    Form = _make_hierarkey_form(["logo"], {"logo": forms.FileField(required=False)})
    form = Form(obj=event, initial={})
    upload = SimpleUploadedFile("n.png", b"imgdata")
    form.cleaned_data = {"logo": upload}
    mocker.patch("pretalx.common.forms.mixins.default_storage.open", return_value=File(BytesIO(b"x"), name="old.png"))
    mock_del = mocker.patch("pretalx.common.forms.mixins.default_storage.delete")
    mock_save = mocker.patch("pretalx.common.forms.mixins.default_storage.save", return_value="saved/n.png")
    mocker.patch.object(form, "get_new_filename", return_value="saved/n.png")
    form.save()
    mock_del.assert_called_once_with("old.png")
    mock_save.assert_called_once()
    assert event.settings.get("logo", as_type=str) == "file://saved/n.png"

@pytest.mark.django_db
def test_U070_BB_02(mocker):
    event = EventFactory()
    Form = _make_hierarkey_form(["logo"], {"logo": forms.FileField(required=False)})
    form = Form(obj=event, initial={})
    form.cleaned_data = {"logo": SimpleUploadedFile("n.png", b"imgdata")}
    mock_del = mocker.patch("pretalx.common.forms.mixins.default_storage.delete")
    mocker.patch("pretalx.common.forms.mixins.default_storage.save", return_value="saved/n2.png")
    form.save()
    mock_del.assert_not_called()
    assert event.settings.get("logo", as_type=str) == "file://saved/n2.png"

@pytest.mark.django_db
def test_U070_BB_03(mocker):
    event = EventFactory()
    event.settings.set("logo", File(BytesIO(b"a"), name="a.png"))
    Form = _make_hierarkey_form(["logo"], {"logo": forms.FileField(required=False)})
    form = Form(obj=event, initial={})
    form.cleaned_data = {"logo": File(BytesIO(b"x"), name="a.png")}
    mock_del = mocker.patch("pretalx.common.forms.mixins.default_storage.delete")
    spy_set = mocker.spy(type(event.settings), "set")
    form.save()
    mock_del.assert_not_called()
    spy_set.assert_not_called()

@pytest.mark.django_db
def test_U070_BB_04(mocker):
    event = EventFactory()
    event.settings.set("logo", File(BytesIO(b"a"), name="a.png"))
    Form = _make_hierarkey_form(["logo"], {"logo": forms.FileField(required=False)})
    form = Form(obj=event, initial={})
    form.cleaned_data = {"logo": False}
    mocker.patch("pretalx.common.forms.mixins.default_storage.open", return_value=File(BytesIO(b"a"), name="a.png"))
    mock_del = mocker.patch("pretalx.common.forms.mixins.default_storage.delete")
    form.save()
    mock_del.assert_called_once_with("a.png")
    assert event.settings.get("logo") is None

@pytest.mark.django_db
def test_U070_BB_05():
    event = EventFactory()
    event.settings.set("y", "val")
    Form = _make_hierarkey_form(["y"], {})
    form = Form(obj=event, initial={})
    form.cleaned_data = {"y": None}
    form.save()
    assert event.settings.get("y") is None

@pytest.mark.django_db
def test_U070_BB_06(mocker):
    event = EventFactory()
    event.settings.set("x", "abc")
    Form = _make_hierarkey_form(["x"], {"x": forms.CharField(required=False)})
    form = Form(obj=event, initial={})
    form.cleaned_data = {"x": "xyz"}
    spy_set = mocker.spy(type(event.settings), "set")
    form.save()
    spy_set.assert_called_once_with(event.settings, "x", "xyz")

@pytest.mark.django_db
def test_U070_BB_07(mocker):
    event = EventFactory()
    event.settings.set("x", "abc")
    Form = _make_hierarkey_form(["x"], {"x": forms.CharField(required=False)})
    form = Form(obj=event, initial={})
    form.cleaned_data = {"x": "abc"}
    spy_set = mocker.spy(type(event.settings), "set")
    form.save()
    spy_set.assert_not_called()

@pytest.mark.django_db
def test_U070_BB_08(mocker):
    event = EventFactory()
    event.settings.set("logo", File(BytesIO(b"old"), name="old.png"))
    Form = _make_hierarkey_form(["logo"], {"logo": forms.FileField(required=False)})
    form = Form(obj=event, initial={})
    form.cleaned_data = {"logo": SimpleUploadedFile("n.png", b"imgdata")}
    mocker.patch("pretalx.common.forms.mixins.default_storage.open", return_value=File(BytesIO(b"old"), name="old.png"))
    mocker.patch("pretalx.common.forms.mixins.default_storage.delete", side_effect=OSError("fail"))
    mocker.patch("pretalx.common.forms.mixins.default_storage.save", return_value="saved/n.png")
    mock_exc = mocker.patch("pretalx.common.forms.mixins.logger.exception")
    form.save()
    mock_exc.assert_called_once()
    assert mock_exc.call_args[0][0] == "Deleting file %s failed."
    assert event.settings.get("logo", as_type=str) == "file://saved/n.png"
