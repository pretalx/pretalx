# U127 · `SubmissionViewSet.get_queryset` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/views/submission.py` (dòng 258–295)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U127_SubmissionViewSet_get_queryset.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 19`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U127-WB-01 | `START → 1 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → 11 → EXIT` | L259→L263 (Sai); L271→L272 (Đúng); L278→L279 (Đúng); L280→L281 (Đúng); L289→L290 (Đúng); L291→L292 (Đúng) |
| P2 | U127-WB-02 | `START → 1 → 3 → 6 → 8 → 10 → 12 → EXIT` | L259→L263 (Sai); L271→L280 (Sai); L280→L282 (Sai); L289→L291 (Sai); L291→L295 (Sai) |
| P3 | U127-WB-03 | `START → 1 → 2 → EXIT` | L259→L261 (Đúng) |
| P4 | U127-WB-04 | `START → 1 → 3 → 4 → 6 → 7 → 8 → 10 → 12 → EXIT` | L259→L263 (Sai); L271→L272 (Đúng); L278→L280 (Sai); L280→L281 (Đúng); L289→L291 (Sai); L291→L295 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U127-WB-01 | P1 | Kịch bản dựng trong test: submission get queryset all expansions and signup annotation | assert result is annotated_qs; assert annotate_calls == [(query, current_schedule)]; assert "speakers__availabilities" in base_prefetches; … (+4 assert) | L259→L263 (Sai); L271→L272 (Đúng); L278→L279 (Đúng); L280→L281 (Đúng); L289→L290 (Đúng); L291→L292 (Đúng) | Pass |
| U127-WB-02 | P2 | Kịch bản dựng trong test: submission get queryset minimal | assert result is query; assert query.order_by_args == ("code",); assert query.prefetch_related_calls == [ ( "sorted-speakers", ("Prefetch", "answers", "answer-qs"), "current-slots", "tags", "resources", ) ] | L259→L263 (Sai); L271→L280 (Sai); L280→L282 (Sai); L289→L291 (Sai); L291→L295 (Sai) | Pass |
| U127-WB-03 | P3 | Kịch bản dựng trong test: submission get queryset returns default without event | assert view.get_queryset() is sentinel_qs | L259→L261 (Đúng) | Pass |
| U127-WB-04 | P4 | Kịch bản dựng trong test: submission get queryset speakers expanded without availabilities | assert ("Prefetch", "speakers__answers", "answer-qs") in base_prefetches; assert "speakers__availabilities" not in base_prefetches | L259→L263 (Sai); L271→L272 (Đúng); L278→L280 (Sai); L280→L281 (Đúng); L289→L291 (Sai); L291→L295 (Sai) | Pass |
