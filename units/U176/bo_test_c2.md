# U176 · `TalkSlot.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/models/slot.py` (dòng 138–154)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U176_TalkSlot_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 14`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U176-WB-01 | `START → 2 → 3 → 2 → 5 → 7 → 8 → 9 → 10 → EXIT` | L142→L143 (lặp); L142→L147 (thoát vòng lặp); L151→L152 (Đúng); L153→L154 (Đúng) |
| P2 | U176-WB-02 | `START → 2 → 3 → 2 → 5 → 7 → 9 → EXIT` | L142→L143 (lặp); L142→L147 (thoát vòng lặp); L151→L153 (Sai); L153→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U176-WB-01 | P1 | Kịch bản dựng trong test: talk slot clean collects all validation errors | assert exc_info.value.message_dict == { "start": ["bad s"], "end": ["bad e", "bad range"], "room": [slot_module.ROOM_HIDDEN_ERROR], }; ném ValidationError | L142→L143 (lặp); L142→L147 (thoát vòng lặp); L151→L152 (Đúng); L153→L154 (Đúng) | Pass |
| U176-WB-02 | P2 | Kịch bản dựng trong test: talk slot clean valid with visible room | Không ném ngoại lệ (test không có assert: chạy hết là đạt) | L142→L143 (lặp); L142→L147 (thoát vòng lặp); L151→L153 (Sai); L153→thoát hàm (Sai) | Pass |
