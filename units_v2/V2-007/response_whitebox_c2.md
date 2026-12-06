# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-007` (`ProfilePictureField.clean`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/forms/fields.py` (dòng 291–350)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_007_ProfilePictureField_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 27`, `E = 39`, `V(G) = 14`, `C2 = 22/22 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-007-WB-01 | `START → 1 → 3 → 7 → 11 → 12 → 13 → EXIT ; START → 1 → 3 → 7 → 11 → 12 → 14 → 15 → EXIT ; START → 1 → 3 → 7 → 11 → 12 → 14 → 16 → 17 → EXIT ; START → 1 → 3 → 7 → 11 → 12 → 14 → 16 → EXIT` | L292→L295 (Sai); L298→L305 (Sai); L305→L312 (Sai); L312→L313 (Đúng); L313→L314 (Đúng); L313→L315 (Sai) |
| P2 | V2-007-WB-02 | `START → 1 → 3 → 7 → 11 → 18 → 19 → 20 → EXIT ; START → 1 → 3 → 7 → 11 → 18 → 19 → 21 → 22 → EXIT ; START → 1 → 3 → 7 → 11 → 18 → 19 → 21 → 23 → 24 → EXIT ; START → 1 → 3 → 7 → 11 → 18 → 19 → 21 → 23 → 25 → EXIT` | L292→L295 (Sai); L298→L305 (Sai); L305→L312 (Sai); L312→L329 (Sai); L329→L330 (Đúng); L330→L331 (Đúng); L330→L332 (Sai); L337→L338 (Đúng); L337→L342 (Sai); L342→L343 (Đúng); L342→L349 (Sai) |
| P3 | V2-007-WB-03 | `START → 1 → 2 → EXIT ; START → 1 → 3 → 7 → 11 → 18 → EXIT` | L292→L293 (Đúng); L292→L295 (Sai); L298→L305 (Sai); L305→L312 (Sai); L312→L329 (Sai); L329→thoát hàm (Sai) |
| P4 | V2-007-WB-04 | `START → 1 → 3 → 4 → 5 → EXIT ; START → 1 → 3 → 7 → 8 → 9 → EXIT ; START → 1 → 3 → 4 → 6 → EXIT ; START → 1 → 3 → 7 → 8 → 10 → EXIT` | L292→L295 (Sai); L298→L299 (Đúng); L298→L305 (Sai); L299→L300 (Đúng); L299→L303 (Sai); L305→L306 (Đúng); L306→L307 (Đúng); L306→L310 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-007-WB-01 | P1 | `test_profile_picture_field_clean_select_branches` | user = SimpleNamespace(pk=7); upload_only_field = ProfilePictureField(user=user, upload_only=True); upload_only_field.clean({'action': 'select_1'}) (+4 thiết lập) | Ném ngoại lệ (pytest.raises(ValidationError)); assert exc_upload_only.value.code == 'invalid'; assert exc_bad_pk.value.code == 'invalid' (+2 assert) | L292→L295 (Sai); L298→L305 (Sai); L305→L312 (Sai); L312→L313 (Đúng); L313→L314 (Đúng); L313→L315 (Sai) | Pass |
| V2-007-WB-02 | P2 | `test_profile_picture_field_clean_upload_branches` | field = ProfilePictureField(required=False); field.clean({'action': 'upload', 'file': None}); bad_type = SimpleUploadedFile('doc.txt', b'hello', content_type='text/plain') (+5 thiết lập) | Ném ngoại lệ (pytest.raises(ValidationError)); assert exc_no_file.value.code == 'required'; assert exc_bad_type.value.code == 'invalid' (+3 assert) | L292→L295 (Sai); L298→L305 (Sai); L305→L312 (Sai); L312→L329 (Sai); L329→L330 (Đúng); L330→L331 (Đúng); L330→L332 (Sai); L337→L338 (Đúng); L337→L342 (Sai); L342→L343 (Đúng); L342→L349 (Sai) | Pass |
| V2-007-WB-03 | P3 | `test_profile_picture_field_clean_non_dict_and_unknown_action` | field = ProfilePictureField(required=False) | assert field.clean('not-a-dict') is None; assert field.clean({'action': 'unknown'}) is None | L292→L293 (Đúng); L292→L295 (Sai); L298→L305 (Sai); L305→L312 (Sai); L312→L329 (Sai); L329→thoát hàm (Sai) | Pass |
| V2-007-WB-04 | P4 | `test_profile_picture_field_clean_keep_and_remove_branches` | optional_field = ProfilePictureField(required=False, current_picture=None); required_no_pic = ProfilePictureField(required=True, current_picture=None); required_no_pic.clean({'action': 'keep'}) (+2 thiết lập) | assert optional_field.clean({'action': 'keep'}) is None; assert optional_field.clean({'action': 'remove'}) is False; Ném ngoại lệ (pytest.raises(ValidationError)) (+3 assert) | L292→L295 (Sai); L298→L299 (Đúng); L298→L305 (Sai); L299→L300 (Đúng); L299→L303 (Sai); L305→L306 (Đúng); L306→L307 (Đúng); L306→L310 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_007_ProfilePictureField_clean.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_007_ProfilePictureField_clean.py
# U041 (ProfilePictureField.clean) — Bộ test Hộp trắng (C2)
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
```
