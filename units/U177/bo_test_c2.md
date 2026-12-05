# U177 · `validate_slot_within_event` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/validators/slot.py` (dòng 8–14)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U177_validate_slot_within_event.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 10`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U177-WB-01 | `START → 1 → 3 → 5 → EXIT` | L9→L11 (Sai); L11→L13 (Sai); L13→thoát hàm (Sai) |
| P2 | U177-WB-02 | `START → 1 → 2 → EXIT` | L9→L10 (Đúng) |
| P3 | U177-WB-03 | `START → 1 → 3 → 5 → 6 → EXIT` | L9→L11 (Sai); L11→L13 (Sai); L13→L14 (Đúng) |
| P4 | U177-WB-04 | `START → 1 → 3 → 4 → EXIT` | L9→L11 (Sai); L11→L12 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U177-WB-01 | P1 | value=datetime.datetime(2025, 5, 1, 10, 0, tzinfo=datetime.timezone.utc); event=namespace(datetime_from=None, datetime_to=None) | Không ném ngoại lệ (test không có assert: chạy hết là đạt) | L9→L11 (Sai); L11→L13 (Sai); L13→thoát hàm (Sai) | Pass |
| U177-WB-02 | P2 | value=None; event=namespace(datetime_from=datetime.datetime(2025, 5, 1, 9, 0, tzinfo=datetime.tim… | Không ném ngoại lệ (test không có assert: chạy hết là đạt) | L9→L10 (Đúng) | Pass |
| U177-WB-03 | P3 | Kịch bản dựng trong test: rejects after end | ném ValidationError | L9→L11 (Sai); L11→L13 (Sai); L13→L14 (Đúng) | Pass |
| U177-WB-04 | P4 | Kịch bản dựng trong test: rejects before start | ném ValidationError | L9→L11 (Sai); L11→L12 (Đúng) | Pass |
