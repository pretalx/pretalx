# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-017` (`HierarkeyMixin.save`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/forms/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_017_HierarkeyMixin_save.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Value = cleaned_data[name] | P1: UploadedFile mới; P2: File không đổi; P3: rỗng (None/False) với FileField; P4: None với field thường; P5: giá trị khác hiện tại; P6: giá trị bằng hiện tại | — |
| File cũ trong settings | P1: có; P2: không | — |
| Default_storage.delete | P1: thành công | P2: raise OSError |
| Field có trong self.fields | P1: có; P2: không (field None) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-017-BB-01` | Phân hoạch | value = cleaned_data[name]: P1; file cũ trong settings: P1; default_storage.delete: P1; field có trong self.fields: P1 | event.settings.logo='old.png' tồn tại; Meta.hierarkey_fields=['logo'] | cleaned_data={'logo':SimpleUploadedFile('n.png',...)} | default_storage.delete('old.png') được gọi; file mới được lưu với tên từ get_new_filename; settings.logo trỏ tới file mới | Đúng như kết quả mong đợi | **Pass** |
| `V2-017-BB-02` | Phân hoạch | value = cleaned_data[name]: P1; file cũ trong settings: P2 | settings.logo chưa có | như trên | không gọi delete; settings.logo được set | Đúng như kết quả mong đợi | **Pass** |
| `V2-017-BB-03` | Phân hoạch | value = cleaned_data[name]: P2 | settings.logo='a.png' | cleaned_data={'logo':File(a.png)} | không đổi settings, không xoá | Đúng như kết quả mong đợi | **Pass** |
| `V2-017-BB-04` | Phân hoạch | value = cleaned_data[name]: P3; file cũ trong settings: P1 | field FileField, settings.logo='a.png' | cleaned_data={'logo':False} | default_storage.delete('a.png'); del settings['logo'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-017-BB-05` | Phân hoạch | value = cleaned_data[name]: P4; field có trong self.fields: P2 | hierarkey_fields có 'y' không nằm trong form.fields | cleaned_data={'y':None} | self.fields.get('y') là None nên không vào nhánh FileField; value None -> del settings['y'] (về mặc định) | Đúng như kết quả mong đợi | **Pass** |
| `V2-017-BB-06` | Phân hoạch | value = cleaned_data[name]: P5 | settings.x='abc' | cleaned_data={'x':'xyz'} | settings.set('x','xyz') | Đúng như kết quả mong đợi | **Pass** |
| `V2-017-BB-07` | Phân hoạch | value = cleaned_data[name]: P6 | settings.x='abc' | cleaned_data={'x':'abc'} | không gọi settings.set | Đúng như kết quả mong đợi | **Pass** |
| `V2-017-BB-08` | Phân hoạch | default_storage.delete: P2 | event.settings.logo='old.png' tồn tại; default_storage.delete raise OSError | UploadedFile mới | logger.exception('Deleting file %s failed.') ; vẫn lưu file mới | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_017_HierarkeyMixin_save.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_017_HierarkeyMixin_save.py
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
```
