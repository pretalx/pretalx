# V2-048 · `find_slots` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/components.py` (dòng 79–88)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_048_find_slots.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 13`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-048-WB-01 | `START → 1 → EXIT` | L81→thoát hàm (thoát vòng lặp) |
| P2 | V2-048-WB-02 | `START → 1 → 2 → 3 → 1 → EXIT ; START → 1 → 2 → 4 → 1 → EXIT ; START → 1 → 2 → 4 → 5 → 1 → EXIT ; START → 1 → 2 → 4 → 5 → 6 → 5 → 1 → EXIT ; START → 1 → 2 → 4 → 5 → 6 → 7 → 5 → 1 → EXIT` | L81→L82 (lặp); L81→thoát hàm (thoát vòng lặp); L82→L83 (Đúng); L82→L84 (Sai); L84→L81 (Sai); L84→L85 (Đúng); L85→L81 (thoát vòng lặp); L85→L86 (lặp); L87→L85 (Sai); L87→L88 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-048-WB-01 | P1 | `test_c2_empty_nodelist` | Gọi `test_c2_empty_nodelist` | assert list(find_slots([])) == [] | L81→thoát hàm (thoát vòng lặp) | Pass |
| V2-048-WB-02 | P2 | `test_c2_all_node_branches_and_loops` | s_top = SlotNode.__new__(SlotNode); s_child = SlotNode.__new__(SlotNode); comp = ComponentNode.__new__(ComponentNode) (+5 thiết lập) | assert result == [s_top, s_child] | L81→L82 (lặp); L81→thoát hàm (thoát vòng lặp); L82→L83 (Đúng); L82→L84 (Sai); L84→L81 (Sai); L84→L85 (Đúng); L85→L81 (thoát vòng lặp); L85→L86 (lặp); L87→L85 (Sai); L87→L88 (Đúng) | Pass |
