"""V2-017 (HierarkeyMixin.save) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Input [self] → value = cleaned_data[name], file cũ trong settings, default_storage.delete, Input [self] → field có trong self.fields
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from io import BytesIO
from types import SimpleNamespace

from django import forms
from django.core.files import File
from django.core.files.uploadedfile import SimpleUploadedFile

from pretalx.common.forms.mixins import HierarkeyMixin


class _FakeSettings:
    def __init__(self, initial_data=None):
        self.data = dict(initial_data or {})

    def freeze(self):
        return dict(self.data)

    def get(self, key, as_type=None):
        val = self.data.get(key)
        if as_type is str and isinstance(val, File):
            return f"file://{val.name}"
        return val

    def set(self, key, value):
        self.data[key] = value

    def __delitem__(self, key):
        self.data.pop(key, None)


def _make_event(initial_settings=None):
    return SimpleNamespace(
        pk=1,
        _meta=SimpleNamespace(model_name="event"),
        settings=_FakeSettings(initial_settings),
    )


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


def test_V2_017_BB_01(mocker):
    event = _make_event({"logo": File(BytesIO(b"old"), name="old.png")})
    Form = _make_hierarkey_form(["logo"], {"logo": forms.FileField(required=False)})
    form = Form(obj=event, initial={})
    upload = SimpleUploadedFile("n.png", b"imgdata")
    form.cleaned_data = {"logo": upload}
    mock_del = mocker.patch("pretalx.common.forms.mixins.default_storage.delete")
    mock_save = mocker.patch(
        "pretalx.common.forms.mixins.default_storage.save", return_value="saved/n.png"
    )
    mocker.patch.object(form, "get_new_filename", return_value="saved/n.png")
    form.save()
    mock_del.assert_called_once_with("old.png")
    mock_save.assert_called_once()
    assert event.settings.get("logo", as_type=str) == "file://saved/n.png"


def test_V2_017_BB_02(mocker):
    event = _make_event()
    Form = _make_hierarkey_form(["logo"], {"logo": forms.FileField(required=False)})
    form = Form(obj=event, initial={})
    form.cleaned_data = {"logo": SimpleUploadedFile("n.png", b"imgdata")}
    mock_del = mocker.patch("pretalx.common.forms.mixins.default_storage.delete")
    mocker.patch(
        "pretalx.common.forms.mixins.default_storage.save", return_value="saved/n2.png"
    )
    form.save()
    mock_del.assert_not_called()
    assert event.settings.get("logo", as_type=str) == "file://saved/n2.png"


def test_V2_017_BB_03(mocker):
    event = _make_event({"logo": File(BytesIO(b"a"), name="a.png")})
    Form = _make_hierarkey_form(["logo"], {"logo": forms.FileField(required=False)})
    form = Form(obj=event, initial={})
    form.cleaned_data = {"logo": File(BytesIO(b"x"), name="a.png")}
    mock_del = mocker.patch("pretalx.common.forms.mixins.default_storage.delete")
    spy_set = mocker.spy(_FakeSettings, "set")
    form.save()
    mock_del.assert_not_called()
    spy_set.assert_not_called()


def test_V2_017_BB_04(mocker):
    event = _make_event({"logo": File(BytesIO(b"a"), name="a.png")})
    Form = _make_hierarkey_form(["logo"], {"logo": forms.FileField(required=False)})
    form = Form(obj=event, initial={})
    form.cleaned_data = {"logo": False}
    mock_del = mocker.patch("pretalx.common.forms.mixins.default_storage.delete")
    form.save()
    mock_del.assert_called_once_with("a.png")
    assert event.settings.get("logo") is None


def test_V2_017_BB_05():
    event = _make_event({"y": "val"})
    Form = _make_hierarkey_form(["y"], {})
    form = Form(obj=event, initial={})
    form.cleaned_data = {"y": None}
    form.save()
    assert event.settings.get("y") is None


def test_V2_017_BB_06(mocker):
    event = _make_event({"x": "abc"})
    Form = _make_hierarkey_form(["x"], {"x": forms.CharField(required=False)})
    form = Form(obj=event, initial={})
    form.cleaned_data = {"x": "xyz"}
    spy_set = mocker.spy(_FakeSettings, "set")
    form.save()
    spy_set.assert_called_once_with(event.settings, "x", "xyz")


def test_V2_017_BB_07(mocker):
    event = _make_event({"x": "abc"})
    Form = _make_hierarkey_form(["x"], {"x": forms.CharField(required=False)})
    form = Form(obj=event, initial={})
    form.cleaned_data = {"x": "abc"}
    spy_set = mocker.spy(_FakeSettings, "set")
    form.save()
    spy_set.assert_not_called()


def test_V2_017_BB_08(mocker):
    event = _make_event({"logo": File(BytesIO(b"old"), name="old.png")})
    Form = _make_hierarkey_form(["logo"], {"logo": forms.FileField(required=False)})
    form = Form(obj=event, initial={})
    form.cleaned_data = {"logo": SimpleUploadedFile("n.png", b"imgdata")}
    mocker.patch(
        "pretalx.common.forms.mixins.default_storage.delete", side_effect=OSError("fail")
    )
    mocker.patch(
        "pretalx.common.forms.mixins.default_storage.save", return_value="saved/n.png"
    )
    mock_exc = mocker.patch("pretalx.common.forms.mixins.logger.exception")
    form.save()
    mock_exc.assert_called_once()
    assert mock_exc.call_args[0][0] == "Deleting file %s failed."
    assert event.settings.get("logo", as_type=str) == "file://saved/n.png"
