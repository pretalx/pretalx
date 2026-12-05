# V2-294 · `validate_event_slug_permitted` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/models/event.py` (dòng 57–86)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_294_validate_event_slug_permitted.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'EXIT', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-294-WB-01 | `START → 1 → EXIT` | L79→thoát hàm (Sai) |
| P2 | V2-294-WB-02 | `START → 1 → 2 → EXIT` | L79→L80 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-294-WB-01 | P1 | `test_V2_294_C2_branch_L79_false_permitted` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_294_validate_event_slug_permitted.py` | L79→thoát hàm (Sai) | Pass |
| V2-294-WB-02 | P2 | `test_V2_294_C2_branch_L79_true_forbidden` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_294_validate_event_slug_permitted.py` | L79→L80 (Đúng) | Pass |
