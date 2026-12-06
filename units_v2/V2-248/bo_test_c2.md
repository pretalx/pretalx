# V2-248 · `prompt_nonempty` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/management/commands/init.py` (dòng 29–33)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_248_prompt_nonempty.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-248-WB-01 | `START → 1 → 2 → 3 → 2 → 4 → EXIT` | L31→L32 (Đúng); L31→L33 (Sai) |
| P2 | V2-248-WB-02 | `START → 1 → 2 → 3 → 2 → 4 → EXIT` | L31→L32 (Đúng); L31→L33 (Sai) |
| P3 | V2-248-WB-03 | `START → 1 → 2 → 4 → EXIT` | L31→L33 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-248-WB-01 | P1 | `test_v2_248_c2_loop_once` | answers = iter(['', 'world']) | assert prompt_nonempty('Enter: ') == 'world' | L31→L32 (Đúng); L31→L33 (Sai) | Pass |
| V2-248-WB-02 | P2 | `test_v2_248_c2_loop_twice` | answers = iter([' ', '', 'done']) | assert prompt_nonempty('Enter: ') == 'done' | L31→L32 (Đúng); L31→L33 (Sai) | Pass |
| V2-248-WB-03 | P3 | `test_v2_248_c2_loop_zero_times` | Gọi `test_v2_248_c2_loop_zero_times` | assert prompt_nonempty('Enter: ') == 'hello' | L31→L33 (Sai) | Pass |
