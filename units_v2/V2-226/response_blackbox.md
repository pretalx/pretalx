# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-226` (`RequestRequire.get_help_text`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/cfp/forms.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_226_RequestRequire_get_help_text.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Giới hạn độ dài tối thiểu (min_length) | Số nguyên (bước nhảy 1) | 10 | 0, 1, 2 (không thể < 0) |
| Giới hạn độ dài tối đa (max_length) | Số nguyên (bước nhảy 1) | 20 | 0, 1, 2 (không thể < 0) |

*Các biến còn lại không có biên số, nên giữ cố định ở mức bình thường khi thử biên:* Văn bản hướng dẫn gốc (text), Đơn vị đếm (count_in).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Giới hạn độ dài tối thiểu (min_length) | P1: bỏ trống hoặc 0 (None hoặc 0) → không kiểm tra tối thiểu; P2: số nguyên dương (≥ 1) → thêm hướng dẫn tối thiểu | không có |
| Giới hạn độ dài tối đa (max_length) | P1: bỏ trống hoặc 0 (None hoặc 0) → không kiểm tra tối đa; P2: số nguyên dương (≥ 1) → thêm hướng dẫn tối đa | không có |
| Văn bản hướng dẫn gốc (text) | P1: rỗng ('' hoặc None) → chỉ trả về câu giới hạn; P2: chuỗi có nội dung → ghép thêm câu giới hạn | không có |
| Đơn vị đếm (count_in) | P1: 'chars' (theo ký tự); P2: 'words' (theo từ) | P3: giá trị khác ('lines') → ném KeyError |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-226-BB-01` | Phân hoạch | min_length: P1; max_length: P1; text: P2; count_in: P1 | - | get_help_text('Hi', None, None, 'chars') | Trả về 'Hi' nguyên văn | Đúng như kết quả mong đợi | **Pass** |
| `V2-226-BB-02` | Phân hoạch | min_length: P2; max_length: P2; text: P2; count_in: P1 | - | get_help_text('Intro', 10, 20, 'chars') | 'Intro Please write between 10 and 20 characters.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-226-BB-03` | Phân hoạch | min_length: P1; max_length: P2; text: P1; count_in: P2 | - | get_help_text('', None, 50, 'words') | 'Please write at most 50 words.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-226-BB-04` | Phân hoạch | min_length: P2; max_length: P2; count_in: P3 | - | get_help_text('', 1, 2, 'lines') | Mong đợi ValueError có thông báo rõ [NGHI LỖI: ném KeyError 'minmaxlines' do tra dict trực tiếp] | Fail (NGHI LỖI: ném KeyError 'minmaxlines' do tra dict trực tiếp) | **Fail** |
| `V2-226-BB-05` | Biên | min_length = 0, max_length = 0 | - | get_help_text('', 0, 0) | Trả về '' | Đúng như kết quả mong đợi | **Pass** |
| `V2-226-BB-06` | Cận biên | min_length = 1 (biên min=1) | - | get_help_text('', 1, None, 'chars') | 'Please write at least 1 characters.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-226-BB-07` | Cận biên | max_length = 1 (biên max=1) | - | get_help_text('', None, 1, 'chars') | 'Please write at most 1 characters.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-226-BB-08` | Cận biên | min_length = 2 (cận biên trên của 1) | - | get_help_text('', 2, None, 'chars') | 'Please write at least 2 characters.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-226-BB-09` | Cận biên | max_length = 2 (cận biên trên của 1) | - | get_help_text('', None, 2, 'chars') | 'Please write at most 2 characters.' | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_226_RequestRequire_get_help_text.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_226_RequestRequire_get_help_text.py
"""V2-226 (RequestRequire.get_help_text) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): min_length, max_length
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): text, count_in
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from functools import partial
import pytest
from django import forms
from pretalx.cfp.forms import CfPFormMixin, RequestRequire
from pretalx.common.templatetags.rich_text import rich_text
from tests.factories import EventFactory

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

class _CfpForm(CfPFormMixin, forms.Form):
    title = forms.CharField(label="Orig", help_text="OrigHelp")

class _NoTitleForm(CfPFormMixin, forms.Form):
    abstract = forms.CharField()

def _make_rr_form(event, with_tags=True, tags_help="", extra_keys=()):
    class _RRForm(RequestRequire, forms.Form):
        abstract = forms.CharField(required=False, help_text="")
        if with_tags:
            tags = forms.MultipleChoiceField(
                choices=[("a", "a")], required=False, help_text=tags_help
            )

        class Meta:
            request_require = ["abstract", *extra_keys]

        def __init__(self, *args, **kwargs):
            self.event = event
            super().__init__(*args, **kwargs)

    return _RRForm()

def _cfp(event, abstract=None, tags=None, count_in="chars", **extra):
    fields = event.cfp.fields
    if abstract is not None:
        fields["abstract"] = abstract
    if tags is not None:
        fields["tags"] = {"visibility": "optional", "min": tags[0], "max": tags[1]}
    fields.update(extra)
    event.cfp.settings["count_length_in"] = count_in
    event.cfp.save()
    return event

def _has_partial(field, func_name):
    return any(
        isinstance(v, partial) and v.func.__name__ == func_name for v in field.validators
    )

@pytest.mark.parametrize('args, expected', [(('Hi', None, None, 'chars'), 'Hi'), (('Intro', 10, 20, 'chars'), 'Intro Please write between 10 and 20 characters.'), (('', None, 50, 'words'), 'Please write at most 50 words.')], ids=['V2-226-BB-01', 'V2-226-BB-02', 'V2-226-BB-03'])
def test_get_help_text(args, expected):
    assert RequestRequire.get_help_text(*args) == expected

# NGHI LỖI: ném KeyError 'minmaxlines' do tra dict trực tiếp
def test_V2_226_BB_04():
    with pytest.raises(ValueError):
        RequestRequire.get_help_text("", 1, 2, "lines")

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize(
    "args, expected",
    [
        (("", 0, 0), ""),
        (("", 1, None, "chars"), "Please write at least 1 characters."),
        (("", None, 1, "chars"), "Please write at most 1 characters."),
        (("", 2, None, "chars"), "Please write at least 2 characters."),
        (("", None, 2, "chars"), "Please write at most 2 characters."),
    ],
    ids=["V2-226-BB-05", "V2-226-BB-06", "V2-226-BB-07", "V2-226-BB-08", "V2-226-BB-09"],
)
def test_get_help_text_bva(args, expected):
    assert RequestRequire.get_help_text(*args) == expected
```
