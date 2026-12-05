# U139 · `CRUDView.get_url_pattern` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/generic.py` (dòng 629–640)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U139_CRUDView_get_url_pattern.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 1`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U139-WB-01 | `START → 1 → EXIT` | action == "list" = Sai; action == "list" = Đúng; action == "create" = Sai; action == "create" = Đúng; action == "detail" = Sai; action == "detail" = Đúng; action == "update" = Sai; action == "update" = Đúng; cls.detail_is_update = Sai; cls.detail_is_update = Đúng; action == "update" = Sai; action == "update" = Đúng; action == "delete" = Đúng |
| P2 | U139-WB-02 | `START → 1 → EXIT` | action == "list" = Sai; action == "create" = Sai; action == "detail" = Sai; action == "update" = Sai; action == "update" = Sai; action == "delete" = Sai |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U139-WB-01 | P1 | Kịch bản dựng trong test: submission content form valid create with scheduling and speaker mail error | assert response.status_code == 302; assert response.url == "/orga/submissions/SUB1/"; assert wip_calls == [(form.instance, {"room": 1})]; … (+2 assert) | action == "list" = Sai; action == "list" = Đúng; action == "create" = Sai; action == "create" = Đúng; action == "detail" = Sai; action == "detail" = Đúng; action == "update" = Sai; action == "update" = Đúng; cls.detail_is_update = Sai; cls.detail_is_update = Đúng; action == "update" = Sai; action == "update" = Đúng; action == "delete" = Đúng | Pass |
| U139-WB-02 | P2 | detail_is_update=False; action='unknown' | expected=None ¦ assert CustomCRUD.get_url_pattern("items", action) == expected | action == "list" = Sai; action == "create" = Sai; action == "detail" = Sai; action == "update" = Sai; action == "update" = Sai; action == "delete" = Sai | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`14/14`).
