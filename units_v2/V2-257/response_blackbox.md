# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-257` (`TemplateColumn.value`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/tables/columns.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_257_TemplateColumn_value.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.placeholder | P1: chuỗi không rỗng (VD "—"); P2: None | không có |
| Giá trị từ super().value(**tham số bổ sung) | P1: bằng self.placeholder (→ trả về ""); P2: khác self.placeholder (→ trả về nguyên result) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-257-BB-01` | Phân hoạch | placeholder: P1; super().value: P1 | stub tables.TemplateColumn.value trả về "—"; self.placeholder = "—" | col.value(record=rec) | Trả về "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-257-BB-02` | Phân hoạch | placeholder: P1; super().value: P2 | stub tables.TemplateColumn.value trả về "Hello"; self.placeholder = "—" | col.value(record=rec) | Trả về "Hello" | Đúng như kết quả mong đợi | **Pass** |
| `V2-257-BB-03` | Phân hoạch | placeholder: P2; super().value: P2 | stub tables.TemplateColumn.value trả về "Hello"; self.placeholder = None | col.value(record=rec) | Trả về "Hello" | Đúng như kết quả mong đợi | **Pass** |
| `V2-257-BB-04` | Phân hoạch | placeholder: P2; super().value: P1 | stub tables.TemplateColumn.value trả về None; self.placeholder = None | col.value(record=rec) | Trả về "" (do None == None) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_257_TemplateColumn_value.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_257_TemplateColumn_value.py
"""V2-257 (TemplateColumn.value) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.placeholder, Giá trị từ super().value(**kwargs)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import django_tables2 as tables

from pretalx.common.tables.columns import TemplateColumn

def test_V2_257_BB_01(monkeypatch):
    received = {}

    def _fake_value(self, **kwargs):
        received.update(kwargs)
        return "—"

    monkeypatch.setattr(tables.TemplateColumn, "value", _fake_value)
    col = TemplateColumn.__new__(TemplateColumn)
    col.placeholder = "—"

    assert col.value(record="rec") == ""
    assert received == {"record": "rec"}

def test_V2_257_BB_02(monkeypatch):
    monkeypatch.setattr(tables.TemplateColumn, "value", lambda self, **kw: "Hello")
    col = TemplateColumn.__new__(TemplateColumn)
    col.placeholder = "—"

    assert col.value(record="rec") == "Hello"

def test_V2_257_BB_03(monkeypatch):
    monkeypatch.setattr(tables.TemplateColumn, "value", lambda self, **kw: "Hello")
    col = TemplateColumn.__new__(TemplateColumn)
    col.placeholder = None

    assert col.value(record="rec") == "Hello"

def test_V2_257_BB_04(monkeypatch):
    monkeypatch.setattr(tables.TemplateColumn, "value", lambda self, **kw: None)
    col = TemplateColumn.__new__(TemplateColumn)
    col.placeholder = None

    assert col.value(record="rec") == ""
```
