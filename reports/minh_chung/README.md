# Minh chứng Chạy & Đo Độ phủ (400 Unit — pretalx)

Thư mục này lưu kết quả chạy thực tế trên máy đối với **4 bộ test theo kỹ thuật** (`bo_test_phan_hoach`, `bo_test_bien`, `bo_test_can_bien`, `bo_test_c2`), kiểm tra chéo bảng phân hoạch/test case và đo độ phủ bằng `coverage.py`.

## Danh mục tệp minh chứng

| Tệp | Nội dung | Lệnh tái lập | Kết quả ghi nhận |
|---|---|---|---|
| [01_blackbox_merge_check.txt](./01_blackbox_merge_check.txt) | Kiểm tra tính nhất quán và gộp bảng Hộp đen 9 lô | `.\.venv\Scripts\python.exe reports\blackbox\merge_blackbox.py` | `2627 TC` cho `400 unit` (`Phân hoạch: 1910`, `Biên: 313`, `Cận biên: 404`); không thiếu unit, không trùng mã TC, `0` mã lớp bỏ sót |
| [02a_bo_test_phan_hoach.txt](./02a_bo_test_phan_hoach.txt) | Log chạy **Bộ test Phân hoạch** (`400` file unit) | `..\.venv\Scripts\python.exe -m pytest -c pytest.ini Unit/bo_test_phan_hoach --no-cov -n 4 -ra` | **`1830 passed, 80 xfailed`** (`31.41s`, `0 failed`) |
| [02b_bo_test_bien.txt](./02b_bo_test_bien.txt) | Log chạy **Bộ test Giá trị biên** (`212` file unit) | `..\.venv\Scripts\python.exe -m pytest -c pytest.ini Unit/bo_test_bien --no-cov -n 4 -ra` | **`308 passed, 5 xfailed`** (`16.60s`, `0 failed`) |
| [02c_bo_test_can_bien.txt](./02c_bo_test_can_bien.txt) | Log chạy **Bộ test Cận biên** (`212` file unit) | `..\.venv\Scripts\python.exe -m pytest -c pytest.ini Unit/bo_test_can_bien --no-cov -n 4 -ra` | **`392 passed, 12 xfailed`** (`18.18s`, `0 failed`) |
| [02_blackbox_pytest_log.txt](./02_blackbox_pytest_log.txt), [02_blackbox_pytest_verbose.txt](./02_blackbox_pytest_verbose.txt), [blackbox_results_by_tc.json](./blackbox_results_by_tc.json) | Log tổng hợp & chi tiết dùng để điền cột `Kết quả thực tế` & `Pass/Fail` cho đủ `2.627` dòng | `tools\fill_blackbox_results.py` | Khớp đủ `2627/2627` TC (`2530 Pass`, `97 XFAIL`, `0 MISSING`) |
| [03_bo_test_c2_run.txt](./03_bo_test_c2_run.txt), [03b_wb_report_summary.txt](./03b_wb_report_summary.txt) | Log chạy **Bộ test Hộp trắng C2** (`400` file unit) + `wb_probe.py` + `wb_report.py` | `pytest Unit/bo_test_c2 -p wb_probe ... --cov=pretalx --cov-branch --cov-context=test` rồi `tools\whitebox\wb_report.py` | **`1217 passed`** (`28.31s`); **`arcs=2636/2636` (`100.0%` C2 trên 340 unit có nhánh)**; `60` unit N/A (`51` unit phủ đủ điều kiện con); chọn `991` TC `Uxxx-WB-nn`; `0` unit hụt nhánh |
| [04_whitebox_coverage_summary.txt](./04_whitebox_coverage_summary.txt) | Bảng độ phủ từng file nguồn từ `.wb_cache/.coverage` | `..\.venv\Scripts\coverage.exe report --rcfile=../pyproject.toml` (từ `kiemthu_tests/`) | Độ phủ toàn codebase riêng bộ 400 unit đạt `56%` (`29550` stmts, `7318` branches); độ phủ C2 trên 400 unit đạt `100%` |
| [05_sample_unit_checks.txt](./05_sample_unit_checks.txt) | Minh chứng chạy lại độc lập từng unit (`U001`, `U038`, `U043`) | `.\chay_test.ps1` / `.\units\U038\chay_unit.ps1` | `U001`: `30/30` (`100%`), `U038`: `10/10` (`100%`), `U043`: `N/A` |
