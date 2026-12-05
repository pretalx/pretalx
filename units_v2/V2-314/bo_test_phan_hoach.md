# V2-314 · `OutboxMailTable.value_template_role` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/tables/mail.py` (dòng 197–200)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_314_OutboxMailTable_value_template_role.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `record.template` | P1: `None` → trả về `None`; P2: đối tượng template khác `None` → kiểm tra `role` | không có | không có biên số – chỉ phân hoạch |
| `record.template.role` | P1: `None` / `""` (falsy) → trả về `None`; P2: chuỗi role khác rỗng → trả về `record.template.role` | không có | độ dài `len(role)`: 0 (`""`), 1 (`"a"`) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-314-BB-01 | `record.template`: P2; `role`: P2 | `record.template = SimpleNamespace(role="new_submission")` | `value_template_role(record)` | Trả về `"new_submission"` | Đúng như kết quả mong đợi | Pass |
| V2-314-BB-02 | `record.template`: P2; `role`: P1 (`None`) | `record.template = SimpleNamespace(role=None)` | `value_template_role(record)` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-314-BB-03 | `record.template`: P2; `role`: P1 (`""`) | `record.template = SimpleNamespace(role="")` | `value_template_role(record)` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-314-BB-04 | `record.template`: P1 (`None`) | `record.template = None` | `value_template_role(record)` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
