# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-238` (`CssField.has_changed`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/forms/fields.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_238_CssField_has_changed.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Disabled | P1: True; P2: False | — |
| Data[0] (upload) | P1: None; P2: khác None (UploadedFile hoặc False) | — |
| Data[1] (text) so với text của initial | P1: giống sau chuẩn hoá; P2: khác | — |
| Data | P1: list 2 phần tử; P2: None/[] -> (None,'') | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-238-BB-01` | Phân hoạch | disabled: P1; data: P1 | field.disabled=True | initial=None, data=[upload,'x'] | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-238-BB-02` | Phân hoạch | disabled: P2; data[0]: P2; data: P1 | disabled=False | initial=None, data=[SimpleUploadedFile('a.css',b''),''] | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-238-BB-03` | Phân hoạch | disabled: P2; data[0]: P1; data[1]: P2; data: P1 | initial là file chứa 'a{}' | data=[None,'b{}'] | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-238-BB-04` | Phân hoạch | disabled: P2; data[0]: P1; data[1]: P1; data: P2 | initial=None | data=None | False (data None -> (None,''); upload None và text '' == '' của initial) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_238_CssField_has_changed.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_238_CssField_has_changed.py
"""V2-238 (CssField.has_changed) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): disabled, data[0] (upload), data[1] (text) so với text của initial, data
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

def test_V2_238_BB_01():
    field = CssField(disabled=True)
    assert field.has_changed(None, [SimpleUploadedFile("a.css", b""), "x"]) is False

def test_V2_238_BB_02():
    assert CssField().has_changed(None, [SimpleUploadedFile("a.css", b""), ""]) is True

def test_V2_238_BB_03():
    initial = ContentFile(b"a{}", name="a.css")
    assert CssField().has_changed(initial, [None, "b{}"]) is True

def test_V2_238_BB_04():
    assert CssField().has_changed(None, None) is False
```
