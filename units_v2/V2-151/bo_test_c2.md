# V2-151 · `default_activitylog_object_link` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/log.py` (dòng 636–642)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_151_default_activitylog_object_link.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'EXIT', 'label': 'Sai'}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-151-WB-01 | `START → 1 → 3 → 4 → EXIT` | L637→L639 (Sai); L641→thoát hàm (Sai) |
| P2 | V2-151-WB-02 | `START → 1 → 3 → 4 → 5 → EXIT` | L637→L639 (Sai); L641→L642 (Đúng) |
| P3 | V2-151-WB-03 | `START → 1 → 2 → EXIT` | L637→L638 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-151-WB-01 | P1 | `test_c2_content_object_empty_text_and_whitespace_link` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_151_default_activitylog_object_link.py` | L637→L639 (Sai); L641→thoát hàm (Sai) | Pass |
| V2-151-WB-02 | P2 | `test_c2_content_object_with_url_and_without_url` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_151_default_activitylog_object_link.py` | L637→L639 (Sai); L641→L642 (Đúng) | Pass |
| V2-151-WB-03 | P3 | `test_c2_no_content_object` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_151_default_activitylog_object_link.py` | L637→L638 (Đúng) | Pass |
