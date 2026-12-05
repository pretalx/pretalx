# Minh chứng Chạy & Đo Độ phủ (400 Unit — pretalx)

Thư mục này lưu kết quả chạy thực tế trên máy đối với bộ test Hộp đen, bộ test Hộp trắng C2, kiểm tra chéo bảng phân hoạch/test case và đo độ phủ bằng `coverage.py`.

## Danh mục tệp minh chứng

| Tệp | Nội dung | Lệnh tái lập | Kết quả ghi nhận |
|---|---|---|---|
| [01_blackbox_merge_check.txt](./01_blackbox_merge_check.txt) | Kiểm tra tính nhất quán và gộp bảng Hộp đen 9 lô | `.\.venv\Scripts\python.exe reports\blackbox\merge_blackbox.py` | `2627 TC` cho `400 unit` (`Phân hoạch: 1910`, `Biên: 313`, `Cận biên: 404`); không thiếu unit, không trùng mã TC, không lệch biên/cận biên, `0` mã lớp bỏ sót |
| [02_blackbox_pytest_log.txt](./02_blackbox_pytest_log.txt) | Log chạy toàn bộ 2.627 test case Hộp đen | `..\.venv\Scripts\python.exe -m pytest -c pytest.ini Unit/blackbox --no-cov -n 4 -ra` (từ `kiemthu_tests/`) | `2530 passed, 97 xfailed, 4 warnings in 83.67s` (`0 failed`; các ca `xfail` là các ca `[NGHI LỖI]`) |
| [02_blackbox_pytest_verbose.txt](./02_blackbox_pytest_verbose.txt), [blackbox_results_by_tc.json](./blackbox_results_by_tc.json) | Log chạy chi tiết từng test case (`-v`) và kết quả JSON dùng để điền cột `Kết quả thực tế` & `Pass/Fail` cho 2.627 TC | `..\.venv\Scripts\python.exe -m pytest -c pytest.ini Unit/blackbox --no-cov -n 4 -v -ra` rồi chạy `tools\fill_blackbox_results.py` | Khớp đủ `2627/2627` TC (`2530 Pass`, `97 XFAIL`, `0 MISSING`) |
| [03_whitebox_run_log.txt](./03_whitebox_run_log.txt) | Log dựng CFG (`wb_cfg.py`), chạy 1.317 test Hộp trắng kèm probe điều kiện (`wb_probe.py`) & `--cov-branch --cov-context=test`, và tổng hợp (`wb_report.py`) | Xem [HUONG_DAN_HOP_TRANG.md](../whitebox/HUONG_DAN_HOP_TRANG.md) | `400 CFGs`; `1317 passed` (`59.15s`); `arcs=2636/2636` (100% C2 trên 340 unit có nhánh); `60` unit N/A (`51` unit phủ đủ bảng điều kiện); chọn ra `991` test case `Uxxx-WB-nn`; `0` unit hụt nhánh |
| [04_whitebox_coverage_summary.txt](./04_whitebox_coverage_summary.txt) | Bảng độ phủ từng file nguồn từ `.wb_cache/.coverage` | `..\.venv\Scripts\coverage.exe report --rcfile=../pyproject.toml` (từ `kiemthu_tests/`, với `COVERAGE_FILE=../.wb_cache/.coverage`) | Độ phủ toàn codebase chỉ tính riêng 400 unit WB đạt `56%` (`29550` stmts, `7318` branches); độ phủ C2 riêng trên 400 unit đạt `100%` (`2636/2636` nhánh trong [TONG_HOP_HOP_TRANG_400.csv](../whitebox/TONG_HOP_HOP_TRANG_400.csv)) |
| [05_sample_unit_checks.txt](./05_sample_unit_checks.txt) | Minh chứng chạy lại độc lập từng unit qua `chay_test.ps1` (`U001`, `U038`, `U043`) | `.\chay_test.ps1` trong từng thư mục `reports/whitebox/units/Uxxx_.../` | `U001`: `5 passed`, `C2 = 30/30 (100.0%)`; `U038`: `6 passed`, `C2 = 10/10 (100.0%)`; `U043`: `1 passed`, `C2 = N/A` |

> **Giải thích nhanh về dòng `FAIL Required test coverage of 100.0% not reached` trong log pytest/coverage**:
> Tệp `pyproject.toml` của dự án gốc `pretalx` cấu hình `fail_under = 100` cho bộ test tổng thể `src/tests/` trên toàn bộ 29.550 dòng lệnh. Khi chạy riêng bộ test cho **400 unit** trong `kiemthu_tests/`, tổng toàn codebase hiển thị ~56%, trong khi độ phủ C2 trên **phạm vi 400 unit được chọn** đạt **2.636/2.636 nhánh (100.0%)** như xác nhận bởi `wb_report.py` và `wb_check_unit.py`.
