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
