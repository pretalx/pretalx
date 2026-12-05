"""V2-157 (TemplateColumn.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): kwargs['context_object_name'], placeholder, template_context
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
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
