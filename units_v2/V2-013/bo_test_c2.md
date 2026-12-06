# V2-013 · `TalkSlotViewSet.get_queryset` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/views/schedule.py` (dòng 312–379)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_013_TalkSlotViewSet_get_queryset.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 24`, `E = 32`, `V(G) = 10`, `C2 = 18/18 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-013-WB-01 | `START → 1 → 3 → 4 → 6 → 7 → 8 → 10 → 12 → 13 → 14 → 15 → 16 → 17 → 19 → 21 → 22 → 24 → EXIT` | L313→L316 (Sai); L316→L317 (Đúng); L326→L327 (Đúng); L328→L333 (Sai); L350→L351 (Đúng); L356→L359 (Đúng); L360→L361 (Đúng); L365→L371 (Sai); L376→L379 (Sai) |
| P2 | V2-013-WB-02 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 9 → 12 → 14 → 19 → 21 → 22 → 23 → EXIT` | L313→L316 (Sai); L316→L319 (Sai); L326→L327 (Đúng); L328→L329 (Đúng); L350→L356 (Sai); L356→L365 (Sai); L365→L371 (Sai); L376→L377 (Đúng) |
| P3 | V2-013-WB-03 | `START → 1 → 3 → 5 → 6 → 11 → 12 → 13 → 14 → 15 → 16 → 18 → 19 → 20 → EXIT` | L313→L316 (Sai); L316→L319 (Sai); L326→L342 (Sai); L350→L351 (Đúng); L356→L359 (Đúng); L360→L363 (Sai); L365→L366 (Đúng) |
| P4 | V2-013-WB-04 | `START → 1 → 2 → EXIT` | L313→L314 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-013-WB-01 | P1 | `test_talk_slot_get_queryset_list_orga_expanded_with_active_filter` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_013_TalkSlotViewSet_get_queryset.py` | L313→L316 (Sai); L316→L317 (Đúng); L326→L327 (Đúng); L328→L333 (Sai); L350→L351 (Đúng); L356→L359 (Đúng); L360→L361 (Đúng); L365→L371 (Sai); L376→L379 (Sai) | Pass |
| V2-013-WB-02 | P2 | `test_talk_slot_get_queryset_list_public_unexpanded_filters_current_schedule` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_013_TalkSlotViewSet_get_queryset.py` | L313→L316 (Sai); L316→L319 (Sai); L326→L327 (Đúng); L328→L329 (Đúng); L350→L356 (Sai); L356→L365 (Sai); L365→L371 (Sai); L376→L377 (Đúng) | Pass |
| V2-013-WB-03 | P3 | `test_talk_slot_get_queryset_retrieve_expanded` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_013_TalkSlotViewSet_get_queryset.py` | L313→L316 (Sai); L316→L319 (Sai); L326→L342 (Sai); L350→L351 (Đúng); L356→L359 (Đúng); L360→L363 (Sai); L365→L366 (Đúng) | Pass |
| V2-013-WB-04 | P4 | `test_talk_slot_get_queryset_returns_default_without_event` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_013_TalkSlotViewSet_get_queryset.py` | L313→L314 (Đúng) | Pass |
