# V2-191 · `TalkSlot.id_suffix` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/models/slot.py` (dòng 220–230)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_191_TalkSlot_id_suffix.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-191-WB-01 | `START → 1 → 2 → EXIT` | L221→L222 (Đúng) |
| P2 | V2-191-WB-02 | `START → 1 → 3 → 4 → EXIT` | L221→L223 (Sai); L228→L229 (Đúng) |
| P3 | V2-191-WB-03 | `START → 1 → 3 → 5 → EXIT` | L221→L223 (Sai); L228→L230 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-191-WB-01 | P1 | `test_V2_191_C2_01_flag_false` | slot = SimpleNamespace(event=SimpleNamespace(get_feature_flag=lambda name: False), submis… | assert TalkSlot.id_suffix.func(slot) == '' | L221→L222 (Đúng) | Pass |
| V2-191-WB-02 | P2 | `test_V2_191_C2_02_flag_true_single_slot` | slot = SimpleNamespace(event=SimpleNamespace(get_feature_flag=lambda name: True), submiss…; qs = MagicMock(); qs.order_by.return_value = [slot] | assert TalkSlot.id_suffix.func(slot) == '' | L221→L223 (Sai); L228→L229 (Đúng) | Pass |
| V2-191-WB-03 | P3 | `test_V2_191_C2_03_flag_true_multiple_slots` | slot = SimpleNamespace(event=SimpleNamespace(get_feature_flag=lambda name: True), submiss…; qs = MagicMock(); qs.order_by.return_value = [object(), slot] | assert TalkSlot.id_suffix.func(slot) == '-1' | L221→L223 (Sai); L228→L230 (Sai) | Pass |
