# U094 · `shortlink_view` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/shortlink.py` (dòng 18–46)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U094_shortlink_view.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 20`, `E = 28`, `V(G) = 10`, `C2 = 18/18 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U094-WB-01 | `START → 1 → 3 → 5 → 6 → 7 → 6 → 13 → 7 → 9 → 11 → 6 → 13 → 14 → 13 → 16 → 14 → 13 → 16 → 18 → EXIT` | L21→L23 (Sai); L23→L25 (Sai); L30→L31 (lặp); L30→L39 (thoát vòng lặp); L31→L35 (Sai); L35→L37 (Sai); L37→L30 (Sai); L39→L40 (lặp); L39→L42 (thoát vòng lặp); L40→L39 (Sai); L44→L46 (Sai) |
| P2 | U094-WB-02 | `START → 6 → 7 → 8 → EXIT` | L30→L31 (lặp); L31→L34 (Đúng) |
| P3 | U094-WB-03 | `START → 6 → 7 → 9 → 10 → EXIT` | L30→L31 (lặp); L31→L35 (Sai); L35→L36 (Đúng) |
| P4 | U094-WB-04 | `START → 6 → 7 → 6 → 13 → 7 → 9 → 11 → 6 → 13 → 14 → 15 → EXIT` | L30→L31 (lặp); L30→L39 (thoát vòng lặp); L31→L35 (Sai); L35→L37 (Sai); L37→L30 (Sai); L39→L40 (lặp); L40→L41 (Đúng) |
| P5 | U094-WB-05 | `START → 6 → 7 → 9 → 11 → 12 → EXIT` | L30→L31 (lặp); L31→L35 (Sai); L35→L37 (Sai); L37→L38 (Đúng) |
| P6 | U094-WB-06 | `START → 1 → 2 → EXIT` | L21→L22 (Đúng) |
| P7 | U094-WB-07 | `START → 1 → 3 → 4 → EXIT` | L21→L23 (Sai); L23→L24 (Đúng) |
| P8 | U094-WB-08 | `START → 6 → 13 → 16 → 17 → EXIT` | L30→L39 (thoát vòng lặp); L39→L42 (thoát vòng lặp); L44→L45 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U094-WB-01 | P1 | Kịch bản dựng trong test: raises 404 when nothing matches | ném Http404 | L21→L23 (Sai); L23→L25 (Sai); L30→L31 (lặp); L30→L39 (thoát vòng lặp); L31→L35 (Sai); L35→L37 (Sai); L37→L30 (Sai); L39→L40 (lặp); L39→L42 (thoát vòng lặp); L40→L39 (Sai); L44→L46 (Sai) | Pass |
| U094-WB-02 | P2 | Kịch bản dựng trong test: speaker admin redirect | assert response.status_code == 302; assert response.url == "/admin/u/" | L30→L31 (lặp); L31→L34 (Đúng) | Pass |
| U094-WB-03 | P3 | Kịch bản dựng trong test: speaker orga redirect | assert response.status_code == 302; assert response.url == "/orga/sp/" | L30→L31 (lặp); L31→L35 (Sai); L35→L36 (Đúng) | Pass |
| U094-WB-04 | P4 | Kịch bản dựng trong test: speaker public redirect | assert response.status_code == 302; assert response.url == "/public/sp/" | L30→L31 (lặp); L30→L39 (thoát vòng lặp); L31→L35 (Sai); L35→L37 (Sai); L37→L30 (Sai); L39→L40 (lặp); L40→L41 (Đúng) | Pass |
| U094-WB-05 | P5 | Kịch bản dựng trong test: speaker self redirect | assert response.status_code == 302; assert response.url == "/user/ev/" | L30→L31 (lặp); L31→L35 (Sai); L35→L37 (Sai); L37→L38 (Đúng) | Pass |
| U094-WB-06 | P6 | allowed_perms=('submission.orga_list_submission',) | expected_url='/orga/sub/' ¦ assert response.status_code == 302; assert response.url == expected_url | L21→L22 (Đúng) | Pass |
| U094-WB-07 | P7 | allowed_perms=('submission.view_public_submission',) | expected_url='/public/sub/' ¦ assert response.status_code == 302; assert response.url == expected_url | L21→L23 (Sai); L23→L24 (Đúng) | Pass |
| U094-WB-08 | P8 | Kịch bản dựng trong test: user admin redirect | assert response.status_code == 302; assert response.url == "/admin/user/" | L30→L39 (thoát vòng lặp); L39→L42 (thoát vòng lặp); L44→L45 (Đúng) | Pass |
