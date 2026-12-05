# U011 · `TableExportForm.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/exports.py` (dòng 27–105)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U011_TableExportForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 17`, `E = 23`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U011-WB-01 | `START → 1 → 3 → 4 → 5 → 4 → 11 → 5 → 4 → 5 → 6 → 7 → 6 → 8 → 9 → 8 → 10 → 11 → 12 → 13 → 14 → EXIT` | L43→L51 (Sai); L73→L74 (lặp); L73→L86 (thoát vòng lặp); L74→L73 (thoát vòng lặp); L74→L75 (lặp); L76→L79 (Đúng); L76→L80 (Sai); L80→L81 (Đúng); L80→L82 (Sai); L94→L95 (Đúng); L98→L99 (Đúng) |
| P2 | U011-WB-02 | `START → 1 → 2 → 4 → 5 → 4 → 11 → 5 → 4 → 5 → 6 → 7 → 6 → 8 → 10 → 11 → 13 → 15 → EXIT` | L43→L44 (Đúng); L73→L74 (lặp); L73→L86 (thoát vòng lặp); L74→L73 (thoát vòng lặp); L74→L75 (lặp); L76→L79 (Đúng); L76→L80 (Sai); L80→L82 (Sai); L94→L98 (Sai); L98→L101 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U011-WB-01 | P1 | Kịch bản dựng trong test: table export form init bound with built table and filterset | assert "save" not in form.fields; assert form.fields["name"].required is False; assert form.fields["serializer"].initial == "csv"; … (+7 assert) | L43→L51 (Sai); L73→L74 (lặp); L73→L86 (thoát vòng lặp); L74→L73 (thoát vòng lặp); L74→L75 (lặp); L76→L79 (Đúng); L76→L80 (Sai); L80→L81 (Đúng); L80→L82 (Sai); L94→L95 (Đúng); L98→L99 (Đúng) | Pass |
| U011-WB-02 | P2 | Kịch bản dựng trong test: table export form init unbound with live table skips filterset | assert "save" in form.fields; assert form.fields["name"].required is True; assert form.fields["csv_header"].initial == "Custom Header"; … (+6 assert) | L43→L44 (Đúng); L73→L74 (lặp); L73→L86 (thoát vòng lặp); L74→L73 (thoát vòng lặp); L74→L75 (lặp); L76→L79 (Đúng); L76→L80 (Sai); L80→L82 (Sai); L94→L98 (Sai); L98→L101 (Sai) | Pass |
