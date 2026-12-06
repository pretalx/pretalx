# V2-310 · `add_html_below_session_pages` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/receivers.py` (dòng 37–45)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_310_add_html_below_session_pages.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-310-WB-01 | `START → 1 → 3 → EXIT` | L43→L45 (Sai) |
| P2 | V2-310-WB-02 | `START → 1 → 3 → EXIT` | L43→L45 (Sai) |
| P3 | V2-310-WB-03 | `START → 1 → 2 → EXIT` | L43→L44 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-310-WB-01 | P1 | `test_add_html_below_session_pages[display_settings0-]` | Tham số (display_settings, expected) = ({}, ''); request = SimpleNamespace(event=SimpleNamespace(display_settings=display_settings)); result = orga_receivers.add_html_below_session_pages(sender=None, request=request, su… | assert result == expected | L43→L45 (Sai) | Pass |
| V2-310-WB-02 | P2 | `test_add_html_below_session_pages[display_settings1-]` | Tham số (display_settings, expected) = ({'texts': {'agenda_session_below': ''}}, ''); request = SimpleNamespace(event=SimpleNamespace(display_settings=display_settings)); result = orga_receivers.add_html_below_session_p… | assert result == expected | L43→L45 (Sai) | Pass |
| V2-310-WB-03 | P3 | `test_add_html_below_session_pages[display_settings2-rendered:**Note**]` | Tham số (display_settings, expected) = ({'texts': {'agenda_session_below': '**Note**'}}, 'rendered:**Note**'); request = SimpleNamespace(event=SimpleNamespace(display_settings=display_settings)); result = orga_receivers… | assert result == expected | L43→L44 (Đúng) | Pass |
