"""V2-157 (TemplateColumn.__init__) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `kwargs["context_object_name"]`, `placeholder`, `template_context` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from pretalx.common.tables.columns import TemplateColumn


def test_v2_157_bb_01_defaults():
    col = TemplateColumn(template_code="x")
    assert col.context_object_name == "record"
    assert col.placeholder == "&mdash;"
    assert col.template_context == {}


def test_v2_157_bb_02_all_custom_options():
    col = TemplateColumn(
        template_code="x",
        context_object_name="submission",
        placeholder="-",
        template_context={"a": 1},
    )
    assert col.context_object_name == "submission"
    assert col.placeholder == "-"
    assert col.template_context == {"a": 1}


def test_v2_157_bb_03_empty_strings():
    col = TemplateColumn(
        template_code="x",
        context_object_name="",
        placeholder="",
    )
    assert col.context_object_name == "record"
    assert col.placeholder == ""


def test_v2_157_bb_04_none_context_object_name_and_empty_dict():
    col = TemplateColumn(
        template_code="x",
        context_object_name=None,
        template_context={},
    )
    assert col.context_object_name == "record"
    assert col.template_context == {}
