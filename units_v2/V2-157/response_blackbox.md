# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-157` (`TemplateColumn.__init__`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/tables/columns.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_157_TemplateColumn___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Tham số bổ sung['context_object_name'] | P1: chuỗi không rỗng → gán self.context_object_name; P2: không truyền, None hoặc '' → giữ mặc định 'record' | Không có |
| Placeholder | P1: None → giữ mặc định '&mdash;'; P2: khác None (kể cả '' hoặc 'N/A') → gán self.placeholder | Không có |
| Template_context | P1: None hoặc {} → self.template_context == {}; P2: dict không rỗng → giữ nguyên dict | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-157-BB-01` | Phân hoạch | context_object_name: P2; placeholder: P1; template_context: P1 | Khởi tạo mặc định | TemplateColumn(template_code='x') | context_object_name == 'record', placeholder == '&mdash;', template_context == {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-157-BB-02` | Phân hoạch | context_object_name: P1; placeholder: P2; template_context: P2 | Truyền đầy đủ tùy chọn | TemplateColumn(template_code='x', context_object_name='submission', placeholder='-', template_context={'a': 1}) | context_object_name == 'submission', placeholder == '-', template_context == {'a': 1} | Đúng như kết quả mong đợi | **Pass** |
| `V2-157-BB-03` | Phân hoạch | context_object_name: P2 (''); placeholder: P2 ('') | Truyền chuỗi rỗng | TemplateColumn(template_code='x', context_object_name='', placeholder='') | context_object_name == 'record', placeholder == '' | Đúng như kết quả mong đợi | **Pass** |
| `V2-157-BB-04` | Phân hoạch | context_object_name: P2 (None); template_context: P1 ({}) | Truyền None và dict rỗng | TemplateColumn(template_code='x', context_object_name=None, template_context={}) | context_object_name == 'record', template_context == {} | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_157_TemplateColumn___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_157_TemplateColumn___init.py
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
```
