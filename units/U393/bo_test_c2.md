# U393 · `question_scope_filters` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/filters.py` (dòng 261–287)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U393_question_scope_filters.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U393-WB-01 | `START → 1 → EXIT` | bound.event.has_active_tracks = Sai |
| P2 | U393-WB-02 | `START → 1 → EXIT` | bound.event.has_active_tracks = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U393-WB-01 | P1 | has_active_tracks=False | assert [flt.name for flt in result] == ["role", "track", "submission_type"]; assert track_qs == (["track-1"] if has_active_tracks else []); assert type_qs == ["type-1"] | bound.event.has_active_tracks = Sai | Pass |
| U393-WB-02 | P2 | has_active_tracks=True | assert [flt.name for flt in result] == ["role", "track", "submission_type"]; assert track_qs == (["track-1"] if has_active_tracks else []); assert type_qs == ["type-1"] | bound.event.has_active_tracks = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
