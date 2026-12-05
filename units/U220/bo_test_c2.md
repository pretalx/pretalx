# U220 · `search_submissions` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/queries/submission.py` (dòng 91–116)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U220_search_submissions.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 15`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U220-WB-01 | `START → 1 → 3 → 5 → 7 → 8 → 9 → 8 → 10 → EXIT` | L99→L101 (Sai); L102→L109 (Sai); L109→L111 (Sai); L112→L113 (lặp); L112→L114 (thoát vòng lặp) |
| P2 | U220-WB-02 | `START → 1 → 3 → 4 → 5 → 6 → EXIT` | L99→L101 (Sai); L102→L103 (Đúng); L109→L110 (Đúng) |
| P3 | U220-WB-03 | `START → 1 → 2 → EXIT` | L99→L100 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U220-WB-01 | P1 | Kịch bản dựng trong test: delegates to search speakers when allowed | assert result == "speaker-result"; assert got_qs is qs; assert got_query == "bob"; … (+3 assert) | L99→L101 (Sai); L102→L109 (Sai); L109→L111 (Sai); L112→L113 (lặp); L112→L114 (thoát vòng lặp) | Pass |
| U220-WB-02 | P2 | Kịch bản dựng trong test: uses anonymised search when cannot view speakers | assert result == "anon-result"; assert captured["args"] == ( qs, "alice", [ "code__icontains", "title__icontains", "description__icontains", "abstract__icontains", "notes__icontains", "internal_notes__icontains", ], ) | L99→L101 (Sai); L102→L103 (Đúng); L109→L110 (Đúng) | Pass |
| U220-WB-03 | P3 | Kịch bản dựng trong test: returns qs when query empty | assert submission_queries.search_submissions(qs, "", can_view_speakers=True) is qs | L99→L100 (Đúng) | Pass |
