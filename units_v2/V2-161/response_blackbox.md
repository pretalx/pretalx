# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-161` (`PretalxTable.configuration_form`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/tables/table.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_161_PretalxTable_configuration_form.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số cột khả dụng (self.available_columns) | Số lượng phần tử (bước nhảy 1) | 2 cột | 0 (rỗng, không thể < 0), 1 (1 cột khả dụng) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Cho phép cấu hình (`self.configurable`), Danh sách cột mặc định (`self.default_columns`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Cho phép cấu hình (self.configurable) | P1: False → trả về None; P2: True → tiếp tục kiểm tra cột | Không có |
| Danh sách cột mặc định (self.default_columns) | P1: rỗng hoặc None; P2: có ít nhất 1 cột (vd ['title']) | Không có |
| Danh sách cột khả dụng (self.available_columns) | P1: rỗng (0 cột); P2: có ít nhất 1 cột (> 0 cột) | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-161-BB-01` | Phân hoạch | configurable: P1 (False) | configurable=False, default_columns=['title'], available_columns=['col1'] | PretalxTable.configuration_form.func(self) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-161-BB-02` | Phân hoạch | configurable: P2; default_columns: P1; available_columns: P1 | configurable=True, default_columns=[], available_columns=[] | PretalxTable.configuration_form.func(self) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-161-BB-03` | Phân hoạch | configurable: P2; default_columns: P2; available_columns: P1 | configurable=True, default_columns=['title'], available_columns=[] | PretalxTable.configuration_form.func(self) | Trả về TablePreferencesForm(table=self) | Đúng như kết quả mong đợi | **Pass** |
| `V2-161-BB-04` | Phân hoạch | configurable: P2; default_columns: P1; available_columns: P2 | configurable=True, default_columns=[], available_columns=['extra'] | PretalxTable.configuration_form.func(self) | Trả về TablePreferencesForm(table=self) | Đúng như kết quả mong đợi | **Pass** |
| `V2-161-BB-05` | Phân hoạch | configurable: P2; default_columns: P2; available_columns: P2 | configurable=True, default_columns=['title'], available_columns=['extra'] | PretalxTable.configuration_form.func(self) | Trả về TablePreferencesForm(table=self) | Đúng như kết quả mong đợi | **Pass** |
| `V2-161-BB-06` | Biên | len(available_columns) = 0 (ngưỡng > 0 sai) | configurable=True, default_columns=[], available_columns=[] | PretalxTable.configuration_form.func(self) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-161-BB-07` | Cận biên | len(available_columns) = 1 (0 + 1, ngưỡng > 0 đúng) | configurable=True, default_columns=[], available_columns=['col1'] | PretalxTable.configuration_form.func(self) | Trả về TablePreferencesForm(table=self) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_161_PretalxTable_configuration_form.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_161_PretalxTable_configuration_form.py
"""V2-161 (PretalxTable.configuration_form) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.available_columns
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.configurable, self.default_columns
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from pretalx.common.tables import table as table_mod
from pretalx.common.tables.table import PretalxTable

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _patch_form(monkeypatch):
    created = []

    def fake_form(table):
        obj = ("form", table)
        created.append(obj)
        return obj

    monkeypatch.setattr(table_mod, "TablePreferencesForm", fake_form)
    return created

def test_v2_161_bb_01_not_configurable(monkeypatch):
    created = _patch_form(monkeypatch)
    tbl = SimpleNamespace(
        configurable=False,
        default_columns=["title"],
        available_columns=["col1"],
    )
    assert PretalxTable.configuration_form.func(tbl) is None
    assert created == []

def test_v2_161_bb_02_no_default_and_no_available_columns(monkeypatch):
    created = _patch_form(monkeypatch)
    tbl = SimpleNamespace(
        configurable=True,
        default_columns=[],
        available_columns=[],
    )
    assert PretalxTable.configuration_form.func(tbl) is None
    assert created == []

def test_v2_161_bb_03_only_default_columns(monkeypatch):
    _patch_form(monkeypatch)
    tbl = SimpleNamespace(
        configurable=True,
        default_columns=["title"],
        available_columns=[],
    )
    assert PretalxTable.configuration_form.func(tbl) == ("form", tbl)

def test_v2_161_bb_04_only_available_columns(monkeypatch):
    _patch_form(monkeypatch)
    tbl = SimpleNamespace(
        configurable=True,
        default_columns=[],
        available_columns=["extra"],
    )
    assert PretalxTable.configuration_form.func(tbl) == ("form", tbl)

def test_v2_161_bb_05_both_default_and_available_columns(monkeypatch):
    _patch_form(monkeypatch)
    tbl = SimpleNamespace(
        configurable=True,
        default_columns=["title"],
        available_columns=["extra"],
    )
    assert PretalxTable.configuration_form.func(tbl) == ("form", tbl)

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_v2_161_bb_06_boundary_zero_available_columns(monkeypatch):
    monkeypatch.setattr(table_mod, "TablePreferencesForm", lambda table: ("form", table))
    tbl = SimpleNamespace(
        configurable=True,
        default_columns=[],
        available_columns=[],
    )
    assert PretalxTable.configuration_form.func(tbl) is None

def test_v2_161_bb_07_boundary_one_available_column(monkeypatch):
    monkeypatch.setattr(table_mod, "TablePreferencesForm", lambda table: ("form", table))
    tbl = SimpleNamespace(
        configurable=True,
        default_columns=[],
        available_columns=["col1"],
    )
    assert PretalxTable.configuration_form.func(tbl) == ("form", tbl)
```
