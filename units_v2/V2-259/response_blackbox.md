# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-259` (`JSONSerializer.render`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/tables/export.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_259_JSONSerializer_render.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số dòng dữ liệu của bảng (table.as_values()) | Số lượng phần tử (bước nhảy 1) | 1 dòng dữ liệu | 0 dòng (chỉ có tiêu đề, min, không thể < 0), 1 dòng (cận biên dưới), 2 dòng (nhiều dòng ngăn cách bởi dấu phẩy) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Số cột mỗi dòng (table.export_column_names()), Luồng ghi tệp đầu ra (file).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số dòng dữ liệu của bảng (table.as_values()) | P1: 0 dòng dữ liệu (chỉ có tiêu đề) → ghi "[]"; P2: 1 dòng dữ liệu → ghi mảng JSON 1 phần tử; P3: từ 2 dòng trở lên → ghi mảng JSON ngăn cách bằng dấu phẩy | P4: iterator rỗng (không có dòng tiêu đề) → ném StopIteration |
| Số cột mỗi dòng (table.export_column_names()) | P1: số phần tử mỗi dòng khớp số tên cột → ghép cặp tạo JSON | P2: số phần tử mỗi dòng không khớp số tên cột → ném ValueError |
| Luồng ghi tệp đầu ra (file) | P1: luồng ghi nhị phân hợp lệ (io.BytesIO) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-259-BB-01` | Phân hoạch | số dòng dữ liệu: P1; số cột: P1; file: P1 | serializer = JSONSerializer() | names=["id", "name"], rows=iter([["ID", "Name"]]), file=BytesIO() | Nội dung ghi vào file là "[]" | Đúng như kết quả mong đợi | **Pass** |
| `V2-259-BB-02` | Phân hoạch | số dòng dữ liệu: P2; số cột: P1; file: P1 | serializer = JSONSerializer() | names=["id", "name"], rows=iter([["ID", "Name"], [1, "Alice"]]), file=BytesIO() | JSON hợp lệ [{"id": 1, "name": "Alice"}], kết thúc bằng "\n]" | Đúng như kết quả mong đợi | **Pass** |
| `V2-259-BB-03` | Phân hoạch | số dòng dữ liệu: P3; số cột: P1; file: P1 | serializer = JSONSerializer() | names=["id", "name"], rows=iter([["ID", "Name"], [1, "A"], [2, "B"]]), file=BytesIO() | JSON hợp lệ [{"id": 1, "name": "A"}, {"id": 2, "name": "B"}], các phần tử ngăn cách bằng ,\n | Đúng như kết quả mong đợi | **Pass** |
| `V2-259-BB-04` | Phân hoạch | số cột: P2 | serializer = JSONSerializer() | names=["id", "name"], rows=iter([["ID", "Name"], [1]]), file=BytesIO() | Ném ValueError | Đúng như kết quả mong đợi | **Pass** |
| `V2-259-BB-05` | Phân hoạch | số dòng dữ liệu: P4 | serializer = JSONSerializer() | names=["id"], rows=iter([]), file=BytesIO() | Ném StopIteration | Đúng như kết quả mong đợi | **Pass** |
| `V2-259-BB-06` | Biên | số dòng dữ liệu = 0 (min, không thể < 0) | serializer = JSONSerializer() | names=["k"], rows=iter([["K"]]), file=BytesIO() | Nội dung ghi chính xác là "[]" | Đúng như kết quả mong đợi | **Pass** |
| `V2-259-BB-07` | Cận biên | số dòng dữ liệu = 1 (cận biên dưới) | serializer = JSONSerializer() | names=["k"], rows=iter([["K"], ["v1"]]), file=BytesIO() | JSON parse ra [{"k": "v1"}], không chứa "},\n" | Đúng như kết quả mong đợi | **Pass** |
| `V2-259-BB-08` | Cận biên | số dòng dữ liệu = 2 (chuyển trạng thái nhiều dòng) | serializer = JSONSerializer() | names=["k"], rows=iter([["K"], ["v1"], ["v2"]]), file=BytesIO() | JSON parse ra [{"k": "v1"}, {"k": "v2"}], chứa "},\n" | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_259_JSONSerializer_render.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_259_JSONSerializer_render.py
"""V2-259 (JSONSerializer.render) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh (OFAT): số dòng dữ liệu của bảng (table.as_values())
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): số cột khớp tiêu đề, file
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import io
import json
from types import SimpleNamespace
import pytest
from pretalx.common.tables.export import JSONSerializer

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _make_table(names, rows):
    return SimpleNamespace(
        export_column_names=lambda: list(names),
        as_values=lambda: iter(rows),
    )

def test_V2_259_BB_01():
    buf = io.BytesIO()
    table = _make_table(["id", "name"], [["ID", "Name"]])
    JSONSerializer(event=SimpleNamespace(locales=["en"])).render(table, buf)
    assert buf.getvalue().decode("utf-8") == "[]"

def test_V2_259_BB_02():
    buf = io.BytesIO()
    table = _make_table(["id", "name"], [["ID", "Name"], [1, "Alice"]])
    JSONSerializer(event=SimpleNamespace(locales=["en"])).render(table, buf)
    raw = buf.getvalue().decode("utf-8").replace("\r\n", "\n")
    assert raw.endswith("\n]")
    assert json.loads(raw) == [{"id": 1, "name": "Alice"}]

def test_V2_259_BB_03():
    buf = io.BytesIO()
    table = _make_table(
        ["id", "name"], [["ID", "Name"], [1, "A"], [2, "B"]]
    )
    JSONSerializer(event=SimpleNamespace(locales=["en"])).render(table, buf)
    raw = buf.getvalue().decode("utf-8").replace("\r\n", "\n")
    assert ",\n" in raw
    assert json.loads(raw) == [{"id": 1, "name": "A"}, {"id": 2, "name": "B"}]

def test_V2_259_BB_04():
    buf = io.BytesIO()
    table = _make_table(["id", "name"], [["ID", "Name"], [1]])
    with pytest.raises(ValueError):
        JSONSerializer(event=SimpleNamespace(locales=["en"])).render(table, buf)

def test_V2_259_BB_05():
    buf = io.BytesIO()
    table = _make_table(["id"], [])
    with pytest.raises(StopIteration):
        JSONSerializer(event=SimpleNamespace(locales=["en"])).render(table, buf)

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_259_BB_06():
    buf = io.BytesIO()
    JSONSerializer(event=SimpleNamespace(locales=["en"])).render(_make_table(["k"], [["K"]]), buf)
    assert buf.getvalue().decode("utf-8") == "[]"

def test_V2_259_BB_07():
    buf = io.BytesIO()
    JSONSerializer(event=SimpleNamespace(locales=["en"])).render(_make_table(["k"], [["K"], ["v1"]]), buf)
    raw = buf.getvalue().decode("utf-8").replace("\r\n", "\n")
    assert "},\n" not in raw
    assert json.loads(raw) == [{"k": "v1"}]

def test_V2_259_BB_08():
    buf = io.BytesIO()
    JSONSerializer(event=SimpleNamespace(locales=["en"])).render(_make_table(["k"], [["K"], ["v1"], ["v2"]]), buf)
    raw = buf.getvalue().decode("utf-8").replace("\r\n", "\n")
    assert "},\n" in raw
    assert json.loads(raw) == [{"k": "v1"}, {"k": "v2"}]
```
