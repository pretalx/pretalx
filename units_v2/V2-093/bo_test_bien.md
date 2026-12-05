# V2-093 · `guess_schedule_version` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/schedule/domain/release.py` (dòng 26–40)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_093_guess_schedule_version.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-093-BB-07 | Biên | `len(version) == 0` (chuỗi rỗng `""`, P4) | `event.current_schedule.version=""` | `guess_schedule_version(event)` | `""` | Đúng như kết quả mong đợi | Pass |
| V2-093-BB-08 | Cận biên | `len(version) == 1` (`0 + 1`, `"0"`, thuần số biên 0, P3) | `event.current_schedule.version="0"` | `guess_schedule_version(event)` | Mong đợi `"1"`; thực tế `"_1"` do rò biến `separator="_"` [NGHI LỖI] | XFAIL (NGHI LỖI: trả về `"_1"` thay vì `"1"`) | XFAIL |
| V2-093-BB-09 | Biên | Độ dài hậu tố sau dấu `.` bằng `0` (`"1."`, P2) | `event.current_schedule.version="1."` | `guess_schedule_version(event)` | `""` | Đúng như kết quả mong đợi | Pass |
| V2-093-BB-10 | Cận biên | Độ dài hậu tố sau dấu `.` bằng `1` (`0 + 1`, giá trị số biên `0`, `"1.0"`, P1) | `event.current_schedule.version="1.0"` | `guess_schedule_version(event)` | `"1.1"` | Đúng như kết quả mong đợi | Pass |
| V2-093-BB-11 | Cận biên | Hậu tố số `9` (tăng số chữ số 1 → 2, `"0.9"`, P1) | `event.current_schedule.version="0.9"` | `guess_schedule_version(event)` | `"0.10"` | Đúng như kết quả mong đợi | Pass |
