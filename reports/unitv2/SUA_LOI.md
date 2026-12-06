# Báo cáo Sửa lỗi 5 Mục — Bộ Kiểm thử Đơn vị 400 Unit v2 (`pretalx`)

Mọi sản phẩm dưới đây đều được sinh lại hoàn toàn bằng script trong `tools/`, không chỉnh sửa tay trực tiếp, không cài thêm package, và không chỉnh sửa mã nguồn gốc `src/pretalx/`.

---

## 1. Tổng hợp số liệu Trước / Sau cho từng mục

| Mục | Mô tả lỗi trước khi sửa | Script sửa & kiểm tra | Số liệu TRƯỚC | Số liệu SAU |
|---|---|---|---:|---:|
| **1. Đường đi CFG trong `bo_test_c2.md`** | Đường đi dựng bằng số dòng thay vì số nút khối cơ bản `cfg.txt`, nối cạnh không tồn tại (vd `V2-093`: `4 → 7 → 5`; `V2-010`: `5 → 8`, `20 → 18`, `17 → EXIT`) | [rebuild_unitv2_c2_docs.py](../../tools/rebuild_unitv2_c2_docs.py) + [verify_unitv2_all5.py](../../tools/verify_unitv2_all5.py) | **484 / 997** đường đi sai cạnh (trên **246 unit**) | **0 / 1,781** đường đi sai cạnh (**0 vi phạm** trên 400 unit) |
| **2. Thiếu cạnh ra ở nút quyết định trong `cfg.txt`** | `wb_cfg.py` loại bỏ toàn bộ cung đi qua dòng `# noqa` (`parser.excluded`) và thiếu cạnh thoát ở `if` cuối `finally:` / `while True:`, làm mất cạnh ra tại `V2-001`, `V2-009`, `V2-010`, `V2-053`, `V2-059`, `V2-247`, `V2-327` | [wb_cfg.py](../../tools/whitebox/wb_cfg.py) + [regen_unitv2_cfg.py](../../tools/regen_unitv2_cfg.py) | **9 nút quyết định** thiếu cạnh ra (ở 7 unit); 2,068 nhánh C2 | **0 nút quyết định** thiếu cạnh ra (400/400 unit đủ ≥ 2 cạnh ra); giữ nguyên **2,068 nhánh C2** |
| **3. EO chung chung & lệch số dòng trong `bo_test_c2.md`** | Cả 400 unit ghi EO chung chung `"Thực thi thành công nhánh đích..."`; 135 unit bị lệch số dòng bảng so với số ca `pytest` thực tế (thiếu mở rộng `parametrize` / chỉ in ca greedy set cover) | [rebuild_unitv2_c2_docs.py](../../tools/rebuild_unitv2_c2_docs.py) + [verify_unitv2_all5.py](../../tools/verify_unitv2_all5.py) | **400/400 unit** EO chung chung; **135/400 unit** lệch số ca | **0/400 unit** EO chung chung (trích `Input` & `EO` cụ thể qua `ast`); **0/400 unit** lệch số ca (**1,186 dòng = 1,186 ca thực thi**) |
| **4. Tiêu đề `CC n` trong `dac_ta.md`** | 370/400 file `units_v2/V2-xxx/dac_ta.md` ghi `"CC n"` thay vì `"V(G) n"` theo đúng ký hiệu giáo trình (Mục 6.4) | [fix_unitv2_dac_ta_vg.py](../../tools/fix_unitv2_dac_ta_vg.py) | **370 / 400** file ghi `CC n` | **0 / 400** file ghi `CC n` (100% đổi sang `V(G) n` từ `reports/unitv2/unitv2_400.csv`) |
| **5. Dùng CSDL thật (`django_db` / `db`) trong `bo_test_hop_den`** | 66/400 file dùng `@pytest.mark.django_db` (cộng thêm 10 file dùng fixture `db` và `tests.factories`), biến unit test thành kiểm thử tích hợp chạm SQLite | Viết lại 76 file sang `unittest.mock` / `SimpleNamespace` / `monkeypatch` + kiểm tra bằng [verify_unitv2_all5.py](../../tools/verify_unitv2_all5.py) | **66** file dùng `django_db` (**76** file chạm DB/fixture `db`) | **0** file dùng `django_db`, **0** file dùng fixture `db` (100% unit test cô lập) |
| **6. Đồng bộ mã test case `Uxxx-BB-nn` → `V2-xxx-BB-nn`** | 97 file `bo_test_hop_den.md`, `.csv` và `.py` còn giữ mã cũ `U002-BB-01` kế thừa từ v1 | [sync_unitv2_bb_ids.py](../../tools/sync_unitv2_bb_ids.py) | **97 / 400** unit dùng mã cũ `Uxxx-BB-nn` | **0 / 400** unit còn mã cũ (đồng bộ 738 mã trên cả `.md`, `.csv`, `.py` và `result.json`) |
| **7. Lưu câu trả lời AI tương ứng 3 prompt từng unit** | Mỗi thư mục `units_v2/V2-xxx/` mới chỉ có 3 file prompt, chưa lưu kèm câu trả lời AI tương ứng | Lưu trực tiếp vào hồ sơ từng unit | **0 / 1,200** file câu trả lời AI | **1,200 / 1,200** file (`response_spec.md`, `response_blackbox.md`, `response_whitebox_c2.md` cho 400 unit) |

---

## 2. Kết quả chạy lại cả 2 bộ test & Đo độ phủ C2

| Bộ kiểm thử | Tổng ca thực thi | Pass | Fail | Độ phủ C2 |
|---|---:|---:|---:|---|
| **Hộp đen hợp nhất** (`Unit_v2/bo_test_hop_den`, 400 file, 0 DB thật) | **2,487** | **2,445 (98.31%)** | **42 (1.69%)** *(giữ nguyên 42 ca Fail do lỗi thật của mã nguồn gốc trên 32 unit, không sửa EO)* | — |
| **Hộp trắng C2** (`Unit_v2/bo_test_c2`, 400 file, 0 DB thật) | **1,186** | **1,186 (100.00%)** | **0 (0.00%)** | **2,068 / 2,068 nhánh (100.00% — 400/400 unit)** |

- **Báo cáo đã cập nhật đồng bộ:**
  - `units_v2/V2-xxx/cfg.txt`, `dac_ta.md`, `bo_test_c2.md/.csv`, `result.json`, `c2_html/` (giao diện gốc `coverage.py` cho cả 400 unit)
  - `reports/unitv2/tong_hop_unitv2_400.html`, `reports/unitv2/BANG_TONG_HOP_UNITV2_400.xlsx`, `reports/unitv2/minh_chung/01_bo_test_hop_den.txt`, `03_bo_test_c2.txt`, `05_thong_ke_pass_fail.txt`, `junit_hop_den.xml`, `junit_c2.xml`.

---

## 3. Danh sách lệnh chạy lại tái lập toàn bộ kết quả (Windows PowerShell)

Chạy từ thư mục gốc `E:\Code\kiemthu\pretalx`:

```powershell
# 1. Sinh lại cfg.txt cho 400 unit & kiểm tra mọi nút quyết định có >= 2 cạnh ra, tổng nhánh = 2068
.\.venv\Scripts\python.exe tools\regen_unitv2_cfg.py

# 2. Chuẩn hóa tiêu đề dac_ta.md từ CC n -> V(G) n theo reports/unitv2/unitv2_400.csv
.\.venv\Scripts\python.exe tools\fix_unitv2_dac_ta_vg.py

# 3. Chạy lại bộ kiểm thử Hộp đen (400 file, không dùng DB thật) -> xuất JUnit XML & log
Push-Location kiemthu_tests
..\.venv\Scripts\python.exe -m pytest -c pytest.ini Unit_v2/bo_test_hop_den -n auto -q --no-cov --junitxml=..\reports\unitv2\minh_chung\junit_hop_den.xml | Tee-Object -FilePath ..\reports\unitv2\minh_chung\01_bo_test_hop_den.txt

# 4. Chạy lại bộ kiểm thử Hộp trắng C2 (400 file) + đo phủ nhánh theo per-test context
Remove-Item -ErrorAction SilentlyContinue ..\.wb_cache\.coverage_v2*
$env:COVERAGE_FILE = '..\.wb_cache\.coverage_v2'
..\.venv\Scripts\python.exe -m pytest -c pytest.ini Unit_v2/bo_test_c2 -n auto -q --cov=pretalx --cov-branch --cov-context=test --cov-fail-under=0 --cov-report= --junitxml=..\reports\unitv2\minh_chung\junit_c2.xml | Tee-Object -FilePath ..\reports\unitv2\minh_chung\03_bo_test_c2.txt
Pop-Location

# 5. Kiểm tra độ phủ C2 đạt 2068/2068 trên 400/400 unit
.\.venv\Scripts\python.exe tools\check_unitv2_c2.py .wb_cache\.coverage_v2

# 6. Sinh lại bo_test_c2.md/.csv (đường đi CFG chuẩn từ coverage.py + Input/EO trích từ AST, đủ 1186 ca)
.\.venv\Scripts\python.exe tools\rebuild_unitv2_c2_docs.py

# 7. Cập nhật result.json, 400 thư mục c2_html/ (giao diện gốc coverage.py), HTML, Excel & thống kê Pass/Fail
.\.venv\Scripts\python.exe tools\gen_per_unit_c2_html_and_reports.py

# 8. Đồng bộ mã Uxxx-BB-nn -> V2-xxx-BB-nn
.\.venv\Scripts\python.exe tools\sync_unitv2_bb_ids.py

# 9. Chạy bộ kiểm tra tự động xác minh cả 5 mục (yêu cầu mọi mục = 0 vi phạm)
.\.venv\Scripts\python.exe tools\verify_unitv2_all5.py
```
