# U012 · `bulk_create_drafts` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/domain/queue.py` (dòng 62–151)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U012_bulk_create_drafts.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 25`, `E = 34`, `V(G) = 11`, `C2 = 20/20 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U012-WB-01 | `START → 2 → 3 → 2 → 19 → 3 → 4 → 5 → 6 → 5 → 7 → 8 → 9 → 8 → 10 → 11 → 10 → 12 → 13 → 12 → 14 → 15 → 14 → 16 → 18 → 20 → 21 → 20 → 23 → 21 → 22 → EXIT` | L113→L114 (lặp); L113→L146 (thoát vòng lặp); L114→L115 (Đúng); L116→L117 (Đúng); L116→L119 (Sai); L120→L121 (Đúng); L120→L123 (Sai); L124→L125 (Đúng); L124→L126 (Sai); L126→L127 (Đúng); L126→L129 (Sai); L130→L131 (Đúng); L130→L133 (Sai); L143→L144 (Đúng); L148→L149 (lặp); L148→L151 (thoát vòng lặp); L149→L150 (Đúng) |
| P2 | U012-WB-02 | `START → 2 → 3 → 2 → 19 → 3 → 5 → 6 → 8 → 10 → 12 → 14 → 16 → 2 → 20 → 21 → 20 → 23 → 21 → 20 → EXIT` | L113→L114 (lặp); L113→L146 (thoát vòng lặp); L114→L116 (Sai); L116→L117 (Đúng); L120→L123 (Sai); L124→L126 (Sai); L126→L129 (Sai); L130→L133 (Sai); L143→L113 (Sai); L148→L149 (lặp); L148→L151 (thoát vòng lặp); L149→L148 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U012-WB-01 | P1 | Kịch bản dựng trong test: deduplicates tracks failures and progress | assert progress_calls == [(1, 4), (2, 4), (3, 4), (4, 4)]; assert failures == 1; assert len(saved_mails) == 1; … (+6 assert) | L113→L114 (lặp); L113→L146 (thoát vòng lặp); L114→L115 (Đúng); L116→L117 (Đúng); L116→L119 (Sai); L120→L121 (Đúng); L120→L123 (Sai); L124→L125 (Đúng); L124→L126 (Sai); L126→L127 (Đúng); L126→L129 (Sai); L130→L131 (Đúng); L130→L133 (Sai); L143→L144 (Đúng); L148→L149 (lặp); L148→L151 (thoát vòng lặp); L149→L150 (Đúng) | Pass |
| U012-WB-02 | P2 | Kịch bản dựng trong test: without progress and save draft returning none | assert saved_mails == []; assert failures == 0 | L113→L114 (lặp); L113→L146 (thoát vòng lặp); L114→L116 (Sai); L116→L117 (Đúng); L120→L123 (Sai); L124→L126 (Sai); L126→L129 (Sai); L130→L133 (Sai); L143→L113 (Sai); L148→L149 (lặp); L148→L151 (thoát vòng lặp); L149→L148 (Sai) | Pass |
