# V2-226 · `RequestRequire.get_help_text` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/forms.py` (dòng 161–181)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_226_RequestRequire_get_help_text.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-226-WB-01 | `START → 1 → 3 → EXIT` | L162→L164 (Sai) |
| P2 | V2-226-WB-02 | `START → 1 → 3 → EXIT` | L162→L164 (Sai) |
| P3 | V2-226-WB-03 | `START → 1 → 3 → EXIT` | L162→L164 (Sai) |
| P4 | V2-226-WB-04 | `START → 1 → 2 → EXIT` | L162→L163 (Đúng) |
| P5 | V2-226-WB-05 | `START → 1 → 3 → EXIT` | L162→L164 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-226-WB-01 | P1 | `test_request_require_get_help_text[Intro:-5-10-words-Intro: Please write between 5 and 10 words.]` | Tham số (text, min_length, max_length, count_in, expected) = ('Base', None, None, 'chars', 'Base'); Gọi `test_request_require_get_help_text` | assert RequestRequire.get_help_text(text, min_length, max_length, count_in) == expected | L162→L164 (Sai) | Pass |
| V2-226-WB-02 | P2 | `test_request_require_get_help_text[-5-None-chars-Please write at least 5 characters.]` | Tham số (text, min_length, max_length, count_in, expected) = ('', 5, 10, 'chars', 'Please write between 5 and 10 characters.'); Gọi `test_request_require_get_help_text` | assert RequestRequire.get_help_text(text, min_length, max_length, count_in) == expected | L162→L164 (Sai) | Pass |
| V2-226-WB-03 | P3 | `test_request_require_get_help_text[-None-10-words-Please write at most 10 words.]` | Tham số (text, min_length, max_length, count_in, expected) = ('Intro:', 5, 10, 'words', 'Intro: Please write between 5 and 10 words.'); Gọi `test_request_require_get_help_text` | assert RequestRequire.get_help_text(text, min_length, max_length, count_in) == expected | L162→L164 (Sai) | Pass |
| V2-226-WB-04 | P4 | `test_request_require_get_help_text[Base-None-None-chars-Base]` | Tham số (text, min_length, max_length, count_in, expected) = ('', 5, None, 'chars', 'Please write at least 5 characters.'); Gọi `test_request_require_get_help_text` | assert RequestRequire.get_help_text(text, min_length, max_length, count_in) == expected | L162→L163 (Đúng) | Pass |
| V2-226-WB-05 | P5 | `test_request_require_get_help_text[-5-10-chars-Please write between 5 and 10 characters.]` | Tham số (text, min_length, max_length, count_in, expected) = ('', None, 10, 'words', 'Please write at most 10 words.'); Gọi `test_request_require_get_help_text` | assert RequestRequire.get_help_text(text, min_length, max_length, count_in) == expected | L162→L164 (Sai) | Pass |
