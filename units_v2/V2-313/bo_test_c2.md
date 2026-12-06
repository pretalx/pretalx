# V2-313 · `OutboxMailTable.value_to_recipients` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/tables/mail.py` (dòng 169–175)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_313_OutboxMailTable_value_to_recipients.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-313-WB-01 | `START → 1 → 2 → 3 → EXIT` | L173→L174 (Đúng) |
| P2 | V2-313-WB-02 | `START → 1 → 3 → EXIT` | L173→L175 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-313-WB-01 | P1 | `test_V2_313_C2_branch_L173_true_has_to` | record = _make_record(['Alice'], 'extra@example.com') | assert OutboxMailTable.value_to_recipients(SimpleNamespace(), record) == ['Alice', 'extra@example.com'] | L173→L174 (Đúng) | Pass |
| V2-313-WB-02 | P2 | `test_V2_313_C2_branch_L173_false_empty_to` | record = _make_record(['Alice', 'Bob'], '') | assert OutboxMailTable.value_to_recipients(SimpleNamespace(), record) == ['Alice', 'Bob'] | L173→L175 (Sai) | Pass |
