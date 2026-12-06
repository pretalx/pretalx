# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-072` (`parse_attributes`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/components.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_072_parse_attributes.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số thuộc tính trong thẻ template | Số lượng phần tử (bước nhảy 1) | 2 thuộc tính | 0 (không thể < 0), 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Định dạng mỗi thuộc tính, Tên thuộc tính so với `props`, Danh sách slot (`slots`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số thuộc tính trong thẻ template | P1: 0 thuộc tính → {}; P2: từ 1 thuộc tính trở lên | — |
| Định dạng mỗi thuộc tính | P1: đúng dạng 'tên=giá_trị' (giá trị có thể chứa '=') | P2: không có dấu '='; P3: có '=' nhưng giá trị rỗng |
| Tên thuộc tính so với props | P1: thuộc props và chưa xuất hiện | P2: không thuộc props (kể cả khi props rỗng); P3: tên thuộc tính trùng lặp |
| Danh sách slot (slots) | P1: rỗng () → không in Slots; P2: có ít nhất 1 slot → in ' Slots: ...' | — |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-072-BB-01` | Phân hoạch | Số thuộc tính: P2; Định dạng: P1; Tên thuộc tính: P1; slots: P2 | parser mock compile_filter; props={'href'}, slots=('body',) | token "{% link href='a=b' %}" | Trả về {'href': parser.compile_filter("'a=b'")} (tách ở dấu '=' đầu tiên) | Đúng như kết quả mong đợi | **Pass** |
| `V2-072-BB-02` | Phân hoạch | Định dạng mỗi thuộc tính: P2 (thiếu '=') | props={'label'} | token '{% button label %}' | TemplateSyntaxError: "{% button %} takes attribute=value pairs, but got 'label'." | Đúng như kết quả mong đợi | **Pass** |
| `V2-072-BB-03` | Phân hoạch | Định dạng mỗi thuộc tính: P3 (giá trị rỗng) | props={'label'} | token '{% button label= %}' | TemplateSyntaxError: "{% button %} takes attribute=value pairs, but got 'label='." | Đúng như kết quả mong đợi | **Pass** |
| `V2-072-BB-04` | Phân hoạch | Tên thuộc tính: P2; slots: P1 | props={'label','color'}, slots=() | token "{% button size='sm' %}" | TemplateSyntaxError: "{% button %} got an unknown attribute 'size'. Accepted attributes: color, label." | Đúng như kết quả mong đợi | **Pass** |
| `V2-072-BB-05` | Phân hoạch | Tên thuộc tính: P2 (props rỗng); slots: P2 | props=set(), slots=('footer','body') | token "{% card x='1' %}" | TemplateSyntaxError: "{% card %} got an unknown attribute 'x'. Accepted attributes: none. Slots: body, footer." | Đúng như kết quả mong đợi | **Pass** |
| `V2-072-BB-06` | Phân hoạch | Tên thuộc tính: P3 (trùng lặp) | props={'label'} | token "{% button label='a' label='b' %}" | TemplateSyntaxError: "{% button %} got the attribute 'label' twice." | Đúng như kết quả mong đợi | **Pass** |
| `V2-072-BB-07` | Biên | Số thuộc tính trong thẻ template = 0; slots: P1 | parser mock compile_filter; props={'label','color'}, slots=() | token '{% button %}' | Trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-072-BB-08` | Cận biên | Số thuộc tính trong thẻ template = 1 | parser mock compile_filter; props={'label','color'}, slots=() | token "{% button label='Save' %}" | Trả về {'label': parser.compile_filter("'Save'")}; compile_filter gọi 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-072-BB-09` | Cận biên | Số thuộc tính trong thẻ template = 2 | parser mock compile_filter; props={'label','color'}, slots=() | token "{% button label='Save' color='danger' %}" | Trả về dict 2 khóa 'label', 'color' | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_072_parse_attributes.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_072_parse_attributes.py
"""V2-072 (parse_attributes) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): Số thuộc tính trong thẻ template
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Định dạng mỗi thuộc tính, Tên thuộc tính so với props, Danh sách slot (slots)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from django.template.base import TemplateSyntaxError
from pretalx.common.components import parse_attributes

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

@pytest.mark.parametrize('bits, props, slots, expected_keys', [(['link', "href='a=b'"], {'href'}, ('body',), {'href': "'a=b'"})], ids=['V2-072-BB-01'])
def test_parse_attributes_valid(mocker, bits, props, slots, expected_keys):
    parser = mocker.MagicMock()
    parser.compile_filter.side_effect = lambda v: f"compiled:{v}"
    token = SimpleNamespace(split_contents=lambda: bits)
    result = parse_attributes(parser, token, props, slots)
    assert result == {k: f"compiled:{v}" for k, v in expected_keys.items()}
    assert parser.compile_filter.call_count == len(expected_keys)

@pytest.mark.parametrize(
    "bits, props, slots, expected_msg",
    [
        (["button", "label"], {"label"}, (), "{% button %} takes attribute=value pairs, but got 'label'."),
        (["button", "label="], {"label"}, (), "{% button %} takes attribute=value pairs, but got 'label='."),
        (
            ["button", "size='sm'"],
            {"label", "color"},
            (),
            "{% button %} got an unknown attribute 'size'. Accepted attributes: color, label.",
        ),
        (
            ["card", "x='1'"],
            set(),
            ("footer", "body"),
            "{% card %} got an unknown attribute 'x'. Accepted attributes: none. Slots: body, footer.",
        ),
        (
            ["button", "label='a'", "label='b'"],
            {"label"},
            (),
            "{% button %} got the attribute 'label' twice.",
        ),
    ],
    ids=["V2-072-BB-02", "V2-072-BB-03", "V2-072-BB-04", "V2-072-BB-05", "V2-072-BB-06"],
)
def test_parse_attributes_errors(mocker, bits, props, slots, expected_msg):
    parser = mocker.MagicMock()
    token = SimpleNamespace(split_contents=lambda: bits)
    with pytest.raises(TemplateSyntaxError) as exc:
        parse_attributes(parser, token, props, slots)
    assert str(exc.value) == expected_msg

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize('bits, props, slots, expected_keys', [(['button'], {'label', 'color'}, (), {}), (['button', "label='Save'"], {'label', 'color'}, (), {'label': "'Save'"}), (['button', "label='Save'", "color='danger'"], {'label', 'color'}, (), {'label': "'Save'", 'color': "'danger'"})], ids=['V2-072-BB-07', 'V2-072-BB-08', 'V2-072-BB-09'])
def test_parse_attributes_valid_bva(mocker, bits, props, slots, expected_keys):
    parser = mocker.MagicMock()
    parser.compile_filter.side_effect = lambda v: f"compiled:{v}"
    token = SimpleNamespace(split_contents=lambda: bits)
    result = parse_attributes(parser, token, props, slots)
    assert result == {k: f"compiled:{v}" for k, v in expected_keys.items()}
    assert parser.compile_filter.call_count == len(expected_keys)
```
