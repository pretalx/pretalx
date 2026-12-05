# V2-104 · `check_celery` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/checks.py` (dòng 30–64)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_104_check_celery.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B7', 'label': 'Sai'}, {'from': 'B6', 'to': 'B9', 'label': ''}, {'from': 'B8', 'to': 'B9', 'label': ''}, {'from': 'B9', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-104-WB-01 | `START → 1 → 3 → 5 → 6 → 8 → EXIT` | L31→L33 (Sai); L33→L38 (Sai); L39→L49 (Sai) |
| P2 | V2-104-WB-02 | `START → 1 → 3 → 4 → EXIT` | L31→L33 (Sai); L33→L36 (Đúng) |
| P3 | V2-104-WB-03 | `START → 1 → 2 → EXIT` | L31→L32 (Đúng) |
| P4 | V2-104-WB-04 | `START → 1 → 3 → 5 → 6 → 7 → EXIT` | L31→L33 (Sai); L33→L38 (Sai); L39→L40 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-104-WB-01 | P1 | `test_c2_broker_ok_and_broker_oserror` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_104_check_celery.py` | L31→L33 (Sai); L33→L38 (Sai); L39→L49 (Sai) | Pass |
| V2-104-WB-02 | P2 | `test_c2_always_eager_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_104_check_celery.py` | L31→L33 (Sai); L33→L36 (Đúng) | Pass |
| V2-104-WB-03 | P3 | `test_c2_app_configs_truthy` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_104_check_celery.py` | L31→L32 (Đúng) | Pass |
| V2-104-WB-04 | P4 | `test_c2_no_result_backend` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_104_check_celery.py` | L31→L33 (Sai); L33→L38 (Sai); L39→L40 (Đúng) | Pass |
