# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-268` (`form_field_choices`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/templatetags/history.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_268_form_field_choices.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số lượng lựa chọn của trường (field.choices) | Số lượng phần tử (bước nhảy 1) | 2 lựa chọn | 0 (biên dưới, không thể < 0), 1 (cận biên dưới) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Trường biểu mẫu (field).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Trường biểu mẫu (field) | P1: Trường ChoiceField hoặc lớp con không phải ModelChoiceField; P2: Trường ModelChoiceField hoặc lớp con; P3: Kiểu trường khác (ví dụ CharField) hoặc None | không có |
| Số lượng lựa chọn của trường (field.choices) | P1: 0 lựa chọn (danh sách rỗng); P2: Từ 1 lựa chọn trở lên | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-268-BB-01` | Phân hoạch | field: P1 (ChoiceField); số lựa chọn: P2 | Không | form_field_choices(forms.ChoiceField(choices=[("a", "Alpha"), ("b", "Beta")])) | {"a": "Alpha", "b": "Beta"} | Đúng như kết quả mong đợi | **Pass** |
| `V2-268-BB-02` | Phân hoạch | field: P1 (MultipleChoiceField) | Không | form_field_choices(forms.MultipleChoiceField(choices=[("x", "X")])) | {"x": "X"} | Đúng như kết quả mong đợi | **Pass** |
| `V2-268-BB-03` | Phân hoạch | field: P2 (ModelChoiceField) | Không | form_field_choices(forms.ModelChoiceField(queryset=None)) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-268-BB-04` | Phân hoạch | field: P3 (CharField) | Không | form_field_choices(forms.CharField()) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-268-BB-05` | Phân hoạch | field: P3 (None) | Không | form_field_choices(None) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-268-BB-06` | Biên | len(field.choices) = 0 (biên dưới, không thể < 0) | Không | form_field_choices(forms.ChoiceField(choices=[])) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-268-BB-07` | Cận biên | len(field.choices) = 1 (cận biên dưới) | Không | form_field_choices(forms.ChoiceField(choices=[("k", "Val")])) | {"k": "Val"} | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_268_form_field_choices.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_268_form_field_choices.py
"""V2-268 (form_field_choices) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): field
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from django import forms
import pytest
from pretalx.common.templatetags.history import form_field_choices

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def test_V2_268_BB_01():
    field = forms.ChoiceField(choices=[("a", "Alpha"), ("b", "Beta")])
    assert form_field_choices(field) == {"a": "Alpha", "b": "Beta"}

def test_V2_268_BB_02():
    field = forms.MultipleChoiceField(choices=[("x", "X")])
    assert form_field_choices(field) == {"x": "X"}

def test_V2_268_BB_03():
    field = forms.ModelChoiceField(queryset=None)
    assert form_field_choices(field) == {}

def test_V2_268_BB_04():
    assert form_field_choices(forms.CharField()) == {}

def test_V2_268_BB_05():
    assert form_field_choices(None) == {}

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_268_BB_06():
    assert form_field_choices(forms.ChoiceField(choices=[])) == {}

def test_V2_268_BB_07():
    assert form_field_choices(forms.ChoiceField(choices=[("k", "Val")])) == {"k": "Val"}
```
