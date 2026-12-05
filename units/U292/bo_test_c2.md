# U292 · `ReviewSubmission.qform` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/review.py` (dòng 622–631)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U292_ReviewSubmission_qform.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U292-WB-01 | `START → 1 → EXIT` | self.request.method == "POST" = Sai; self.request.method == "POST" = Sai |
| P2 | U292-WB-02 | `START → 1 → EXIT` | self.request.method == "POST" = Đúng; self.request.method == "POST" = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U292-WB-01 | P1 | method='GET' | assert view.qform == "qform-obj"; assert captured["target"] == "reviewer"; assert captured["data"] == (request.POST if method == "POST" else None); … (+1 assert) | self.request.method == "POST" = Sai; self.request.method == "POST" = Sai | Pass |
| U292-WB-02 | P2 | method='POST' | assert view.qform == "qform-obj"; assert captured["target"] == "reviewer"; assert captured["data"] == (request.POST if method == "POST" else None); … (+1 assert) | self.request.method == "POST" = Đúng; self.request.method == "POST" = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`4/4`).
