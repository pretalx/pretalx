# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-237` (`CssField.clean`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/forms/fields.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_237_CssField_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Value (list [upload, text]) | P1: [None,''] (rỗng); P2: [UploadedFile css,'']; P3: [None,'css mới']; P4: [None, text trùng _current_text]; P5: [False,''] (xoá file) | P6: không phải list (vd 'abc') |
| Required | P1: False; P2: True | — |
| _current_text (CSS hiện có) | P1: ''; P2: 'body{color:red}' | — |
| Nội dung CSS | P1: CSS hợp lệ | P2: CSS sai cú pháp / bị cấm bởi validate_css |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-237-BB-01` | Phân hoạch | value: P1; required: P1; _current_text: P1 | CssField(required=False), _current_text='' | value=[None,''] | trả None; _needs_validation_tail=True và validate(None) không raise | Đúng như kết quả mong đợi | **Pass** |
| `V2-237-BB-02` | Phân hoạch | value: P1; required: P2 | CssField(required=True) | value=[None,''] | ValidationError 'This field is required.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-237-BB-03` | Phân hoạch | value: P2; required: P1; _current_text: P1; nội dung CSS: P1 | _current_text='' | [SimpleUploadedFile('a.css', b'body{color:red}'), ''] | trả chính upload đó | Đúng như kết quả mong đợi | **Pass** |
| `V2-237-BB-04` | Phân hoạch | value: P3; required: P1; _current_text: P1; nội dung CSS: P1 | _current_text='' | [None,'body{color:blue}'] | trả ContentFile name='custom.css', nội dung b'body{color:blue}' | Đúng như kết quả mong đợi | **Pass** |
| `V2-237-BB-05` | Phân hoạch | value: P4; _current_text: P2 | _current_text='body{color:red}' | [None,'body{color:red}\r\n'] | trả None (text sau chuẩn hoá trùng hiện tại) | Đúng như kết quả mong đợi | **Pass** |
| `V2-237-BB-06` | Phân hoạch | value: P5; _current_text: P1 | _current_text='' | [False,''] | trả False | Đúng như kết quả mong đợi | **Pass** |
| `V2-237-BB-07` | Phân hoạch | value: P3; nội dung CSS: P2 | _current_text='' | [None,'body{color:}'] | ValidationError (thông điệp dòng đầu của lỗi cssutils) | Đúng như kết quả mong đợi | **Pass** |
| `V2-237-BB-08` | Phân hoạch | value: P6 | - | value='abc' | ValidationError 'Enter a list of values.' | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_237_CssField_clean.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_237_CssField_clean.py
"""V2-237 (CssField.clean) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): value (list [upload, text]), required, _current_text (CSS hiện có), nội dung CSS
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt

import io

import pytest

from django.core.files import File

from django.core.files.base import ContentFile

from django.core.files.uploadedfile import SimpleUploadedFile

from django.forms import ValidationError

from django.test import override_settings

from django.utils import timezone

from PIL import Image

from pretalx.common.forms.fields import (
    AvailabilitiesField,
    CssField,
    DateTimeField,
    ImageField,
    ProfilePictureField,
)

from tests.factories import ProfilePictureFactory, UserFactory

INVALID_IMAGE = (
    "Upload a valid image. The file you uploaded was either not an image or a "
    "corrupted image."
)

def _png_bytes():
    buf = io.BytesIO()
    Image.new("RGB", (1, 1)).save(buf, format="PNG")
    return buf.getvalue()

def _png(name="a.png", size=None, content_type="image/png"):
    f = SimpleUploadedFile(name, _png_bytes(), content_type)
    if size is not None:
        f.size = size
    return f

def _messages(exc):
    return [str(m) for m in exc.value.messages]

def _css(current="", required=False):
    field = CssField(required=required)
    field._current_text = current
    return field

A1 = {"start": "2024-01-01T10:00", "end": "2024-01-01T12:00"}

A2 = {"start": "2024-01-02T10:00", "end": "2024-01-02T12:00"}

A3 = {"start": "2024-01-03T10:00", "end": "2024-01-03T12:00"}

def test_V2_237_BB_01():
    field = _css()
    assert field.clean([None, ""]) is None
    assert field._needs_validation_tail is True
    field.validate(None)

def test_V2_237_BB_02():
    with pytest.raises(ValidationError, match="This field is required."):
        _css(required=True).clean([None, ""])

def test_V2_237_BB_03():
    upload = SimpleUploadedFile("a.css", b"body{color:red}")
    assert _css().clean([upload, ""]) is upload

def test_V2_237_BB_04():
    result = _css().clean([None, "body{color:blue}"])
    assert isinstance(result, ContentFile)
    assert result.name == "custom.css"
    result.seek(0)
    assert result.read() == b"body{color:blue}"

def test_V2_237_BB_05():
    assert _css(current="body{color:red}").clean([None, "body{color:red}\r\n"]) is None

def test_V2_237_BB_06():
    assert _css().clean([False, ""]) is False

def test_V2_237_BB_07():
    # SAI_BANG_A: 'body{' hợp lệ với cssutils, dùng 'body{color:}' để gây lỗi parser
    with pytest.raises(ValidationError) as exc:
        _css().clean([None, "body{color:}"])
    assert _messages(exc)[0].startswith("Property: No property value found")

def test_V2_237_BB_08():
    with pytest.raises(ValidationError, match="Enter a list of values."):
        _css().clean("abc")
```
