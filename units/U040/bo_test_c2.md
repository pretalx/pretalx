# U040 · `SubmitWizard.done` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/views/wizard.py` (dòng 114–161)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U040_SubmitWizard_done.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 19`, `E = 26`, `V(G) = 9`, `C2 = 16/16 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U040-WB-01 | `START → 1 → 3 → 4 → 5 → 4 → 9 → 5 → 6 → 8 → 9 → 11 → 12 → 13 → 14 → 13 → 17 → 14 → 13 → 14 → 15 → EXIT` | L116→L129 (Sai); L131→L132 (lặp); L131→L139 (thoát vòng lặp); L132→L133 (Đúng); L133→L136 (Sai); L141→L145 (Sai); L147→L150 (Đúng); L153→L154 (lặp); L153→L159 (thoát vòng lặp); L154→L153 (Sai); L154→L155 (Đúng) |
| P2 | U040-WB-02 | `START → 1 → 3 → 4 → 5 → 4 → 5 → 6 → 7 → EXIT` | L116→L129 (Sai); L131→L132 (lặp); L132→L131 (Sai); L132→L133 (Đúng); L133→L134 (Đúng) |
| P3 | U040-WB-03 | `START → 1 → 3 → 4 → 5 → 4 → 9 → 5 → 6 → 8 → 9 → 11 → 13 → 14 → 13 → 14 → 15 → EXIT` | L116→L129 (Sai); L131→L132 (lặp); L131→L139 (thoát vòng lặp); L132→L133 (Đúng); L133→L136 (Sai); L141→L145 (Sai); L147→L153 (Sai); L153→L154 (lặp); L154→L153 (Sai); L154→L155 (Đúng) |
| P4 | U040-WB-04 | `START → 1 → 2 → EXIT` | L116→L126 (Đúng) |
| P5 | U040-WB-05 | `START → 1 → 3 → 4 → 5 → 4 → 9 → 5 → 6 → 8 → 9 → 10 → EXIT` | L116→L129 (Sai); L131→L132 (lặp); L131→L139 (thoát vòng lặp); L132→L133 (Đúng); L133→L136 (Sai); L141→L142 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U040-WB-01 | P1 | Kịch bản dựng trong test: submit wizard done converts to draft when limit reached | assert resp.status_code == 302; assert deleted_keys == ["cfp_submit:sess-1:tmp123"]; assert msgs == [("error", "Limit hit")]; … (+3 assert) | L116→L129 (Sai); L131→L132 (lặp); L131→L139 (thoát vòng lặp); L132→L133 (Đúng); L133→L136 (Sai); L141→L145 (Sai); L147→L150 (Đúng); L153→L154 (lặp); L153→L159 (thoát vòng lặp); L154→L153 (Sai); L154→L155 (Đúng) | Pass |
| U040-WB-02 | P2 | Kịch bản dựng trong test: submit wizard done redirects to incomplete step | assert resp.status_code == 302; assert resp.content == b"/step/info/?draft=1" | L116→L129 (Sai); L131→L132 (lặp); L132→L131 (Sai); L132→L133 (Đúng); L133→L134 (Đúng) | Pass |
| U040-WB-03 | P3 | Kịch bản dựng trong test: submit wizard done clears lock and reraises on exception | assert deleted_keys == ["cfp_submit:sess-1:tmp123"]; ném RuntimeError | L116→L129 (Sai); L131→L132 (lặp); L131→L139 (thoát vòng lặp); L132→L133 (Đúng); L133→L136 (Sai); L141→L145 (Sai); L147→L153 (Sai); L153→L154 (lặp); L154→L153 (Sai); L154→L155 (Đúng) | Pass |
| U040-WB-04 | P4 | Kịch bản dựng trong test: submit wizard done redirects on existing non draft submission | assert resp.status_code == 302; assert resp.content == b"/ev/me/submissions/" | L116→L126 (Đúng) | Pass |
| U040-WB-05 | P5 | Kịch bản dựng trong test: submit wizard done redirects when lock already held | assert resp.status_code == 302; assert resp.content == b"/ev/me/submissions/" | L116→L129 (Sai); L131→L132 (lặp); L131→L139 (thoát vòng lặp); L132→L133 (Đúng); L133→L136 (Sai); L141→L142 (Đúng) | Pass |
