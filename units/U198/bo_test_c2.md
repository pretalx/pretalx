# U198 · `Submission.active_resources` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 636–643)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U198_Submission_active_resources.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U198-WB-01 | `START → 1 → EXIT` | for resource in self.resources.all() = lặp; for resource in self.resources.all() = thoát; resource.link = Sai; resource.link = Đúng; resource.resource = Sai; resource.resource = Đúng; resource.link = Sai; resource.link = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U198-WB-01 | P1 | Kịch bản dựng trong test: filters and sorts | assert result == [r_file, r_link_a, r_link_b] | for resource in self.resources.all() = lặp; for resource in self.resources.all() = thoát; resource.link = Sai; resource.link = Đúng; resource.resource = Sai; resource.resource = Đúng; resource.link = Sai; resource.link = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`8/8`).
