# V2-302 · `deliver_payload` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/domain/smtp.py` (dòng 202–238)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_302_deliver_payload.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-302-WB-01 | `START → 1 → 3 → EXIT` | L224→L226 (Sai) |
| P2 | V2-302-WB-02 | `START → 1 → 2 → EXIT` | L224→L225 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-302-WB-01 | P1 | `test_deliver_payload_builds_and_sends_message` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_302_deliver_payload.py` | L224→L226 (Sai) | Pass |
| V2-302-WB-02 | P2 | `test_deliver_payload_noops_when_filtered_empty` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_302_deliver_payload.py` | L224→L225 (Đúng) | Pass |
