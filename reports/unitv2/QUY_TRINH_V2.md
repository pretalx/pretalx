# Quy trình kiểm thử đơn vị v2: các bước, công cụ và sản phẩm

Tài liệu này cho biết mỗi sản phẩm trong `units_v2/`, `kiemthu_tests/Unit_v2/` và `reports/unitv2/` được tạo ở bước nào, bằng công cụ nào, từ đầu vào nào.

Mọi lệnh đều chạy từ thư mục gốc `pretalx/`, bằng Python trong `.venv`.

Quy trình chia hai phần:

- **Phần A (bước 1–4)** chỉ chạy một lần, theo đúng thứ tự lịch sử. Mỗi bước có commit tương ứng để đối chiếu. Không chạy lại phần này trên thư mục hiện tại, vì các script ở đây ghi đè những tệp đã được xử lý ở bước sau.
- **Phần B (bước 5–9)** chạy lại được bất kỳ lúc nào. Chạy theo thứ tự sẽ sinh lại toàn bộ kết quả và báo cáo hiện có.

```
unitv2_400.csv ─► hồ sơ unit (source, context, cfg, prompt) ─► AI: đặc tả + test ─► chuẩn hoá bộ hộp đen
                                                                                          │
     báo cáo ◄── tài liệu C2 ◄── đo C2 ◄── chạy 2 bộ test ◄── cfg.txt, V(G), mã test ◄────┘
```

---

## Phần A. Các bước chỉ chạy một lần

### Bước 1. Chọn 400 unit

| | |
|---|---|
| Công cụ | `tools/select_units_v2.py` |
| Đầu vào | mã nguồn `src/pretalx/`; phạm vi lấy từ `tools/count_testable_units.py`; CFG tính bằng `tools/whitebox/wb_cfg.py` |
| Sản phẩm | `reports/unitv2/unitv2_400.csv`, `unitv2_candidates.csv`, `unitv2_400_summary.json` |
| Commit | `1a7cca9f5` |

Tiêu chí lọc và phễu số lượng nằm trong [README.md](README.md). Script dùng seed cố định, nên chạy lại vẫn ra đúng danh sách cũ. Đây là bước duy nhất của phần A chạy lại được mà không ghi đè tệp nào khác.

```powershell
.venv\Scripts\python.exe tools\select_units_v2.py
```

### Bước 2. Tạo hồ sơ cho từng unit

| | |
|---|---|
| Công cụ | `tools/build_unitv2_dossiers.py` |
| Đầu vào | `unitv2_400.csv`; 3 prompt mẫu trong `prompts/` (`01_prompt_dac_ta_unit.md`, `02_prompt_hop_den.md`, `03_prompt_hop_trang_c2.md`) |
| Sản phẩm | trong mỗi `units_v2/V2-xxx/`: `source.py`, `context.json` (driver và các phụ thuộc cần stub), `cfg.txt`, `prompt_dac_ta.md`, `prompt_hop_trang.md` |
| Commit | `4efee4937` |

Có 98 unit trùng với bộ cũ U001–U400. Với các unit này, script chép sang đặc tả và test đã có từ bộ cũ thay vì viết mới. Danh sách ánh xạ U→V2 nằm trong `context.json` của từng unit.

### Bước 3. AI viết đặc tả và test cho 302 unit mới

| | |
|---|---|
| Công cụ | không có script; dùng AI với các prompt sinh ở bước 2 |
| Đầu vào | `prompt_dac_ta.md` → `dac_ta.md` → `prompt_hop_den.md` (được điền từ đặc tả) → bộ test hộp đen; `prompt_hop_trang.md` + `cfg.txt` → bộ test C2 |
| Sản phẩm | `dac_ta.md`; `bo_test_phan_hoach.*` và `bo_test_bien.*` (hộp đen); `bo_test_c2.*`; các tệp test trong `kiemthu_tests/Unit_v2/` |
| Commit | `c5f2d967a` |

> Câu trả lời gốc của AI cho từng prompt: *(phần đang bổ sung)*.

### Bước 4. Chuẩn hoá bộ test hộp đen theo giáo trình (chương 5)

Các script dưới đây biến đổi bộ hộp đen ở bước 3. Đã chạy đúng một lần, theo thứ tự sau:

| # | Công cụ | Việc làm | Commit |
|---|---|---|---|
| 4.1 | `tools/upgrade_unitv2_blackbox_docs.py` | Bổ sung giá trị bình thường (nom), bước nhảy ε và nguyên tắc thay đổi từng biến một (OFAT) vào bảng biên và bảng phân hoạch; sinh `blackbox_robust_audit.json` | `62508636d` |
| 4.2 | `tools/merge_unitv2_blackbox.py` | Gộp `bo_test_phan_hoach` + `bo_test_bien` thành một bộ `bo_test_hop_den` (phân hoạch yếu + biên mạnh) | `e36a075de` |
| 4.3 | `tools/reformat_unitv2_hop_den.py` | Tách mục phân tích biên và mục phân hoạch trong `bo_test_hop_den.md` | `46fbe0620` |
| 4.4 | `tools/audit_unitv2_hop_den.py` | Kiểm tra bảng biên/phân hoạch và đồng bộ 1–1 giữa `.md`, `.csv` và `.py` | `f64d31616` |
| 4.5 | `tools/strip_unitv2_xfail.py` | Bỏ `xfail`. Ca nghi lỗi mã nguồn giữ nguyên EO và được ghi là Fail | `ce9f1160c` |
| 4.6 | `tools/sync_unitv2_bb_ids.py` | Đổi mã ca cũ `Uxxx-BB-nn` thành `V2-xxx-BB-nn` trong `.md`, `.csv`, `.py` và `dac_ta.md`. Chạy lại không thay đổi gì | *(chưa commit)* |

Ở bước 4.4 không có EO nào bị sửa cho khớp với kết quả chạy. Bằng chứng: danh sách 42 ca Fail trước và sau các lần sửa ở phần B giống hệt nhau (`minh_chung/01_bo_test_hop_den.txt`).

---

## Phần B. Các bước chạy lại được

Chạy lần lượt từ bước 5 đến bước 9. Mỗi bước chỉ đọc sản phẩm của các bước trước nó.

### Bước 5. Sinh lại CFG và V(G)

| # | Công cụ | Đầu vào | Sản phẩm |
|---|---|---|---|
| 5.1 | `tools/regen_unitv2_cfg.py` | `tools/whitebox/wb_cfg.py`, `source.py` | `units_v2/V2-xxx/cfg.txt`. Tự kiểm tra: mọi nút quyết định có ≥ 2 cạnh ra; tổng 2068 nhánh |
| 5.2 | `tools/fix_unitv2_dac_ta_vg.py` | `unitv2_400.csv` | Dòng tiêu đề của `dac_ta.md` ghi `V(G) n` |

```powershell
.venv\Scripts\python.exe tools\regen_unitv2_cfg.py
.venv\Scripts\python.exe tools\fix_unitv2_dac_ta_vg.py
```

### Bước 6. Chạy bộ test hộp đen

| | |
|---|---|
| Đầu vào | `kiemthu_tests/Unit_v2/bo_test_hop_den/` (400 tệp, dùng stub/mock, không dùng CSDL thật) |
| Sản phẩm | `reports/unitv2/minh_chung/junit_hop_den.xml`, `01_bo_test_hop_den.txt` |

```powershell
Push-Location kiemthu_tests
..\.venv\Scripts\python.exe -m pytest -c pytest.ini Unit_v2/bo_test_hop_den -n auto -q --no-cov --junitxml=..\reports\unitv2\minh_chung\junit_hop_den.xml | Tee-Object -FilePath ..\reports\unitv2\minh_chung\01_bo_test_hop_den.txt
Pop-Location
```

### Bước 7. Chạy bộ test C2 và đo phủ nhánh

| # | Công cụ | Đầu vào | Sản phẩm |
|---|---|---|---|
| 7.1 | pytest + coverage.py (`--cov-branch --cov-context=test`) | `kiemthu_tests/Unit_v2/bo_test_c2/` | `.wb_cache/.coverage_v2`, `minh_chung/junit_c2.xml`, `03_bo_test_c2.txt` |
| 7.2 | `tools/check_unitv2_c2.py` | `.coverage_v2` + `cfg` của từng unit | `reports/unitv2/c2_coverage_v2.json` (nhánh đã phủ / tổng nhánh cho từng unit) |
| 7.3 | `tools/audit_unitv2_c2.py` | các tệp test | Chỉ in kết quả kiểm tra: mỗi tệp test có thật sự gọi đúng unit của nó không |

```powershell
Push-Location kiemthu_tests
Remove-Item -ErrorAction SilentlyContinue ..\.wb_cache\.coverage_v2*
$env:COVERAGE_FILE = '..\.wb_cache\.coverage_v2'
..\.venv\Scripts\python.exe -m pytest -c pytest.ini Unit_v2/bo_test_c2 -n auto -q --cov=pretalx --cov-branch --cov-context=test --cov-fail-under=0 --cov-report= --junitxml=..\reports\unitv2\minh_chung\junit_c2.xml | Tee-Object -FilePath ..\reports\unitv2\minh_chung\03_bo_test_c2.txt
Pop-Location
.venv\Scripts\python.exe tools\check_unitv2_c2.py .wb_cache\.coverage_v2
.venv\Scripts\python.exe tools\audit_unitv2_c2.py
```

### Bước 8. Sinh tài liệu C2 và báo cáo

| # | Công cụ | Đầu vào | Sản phẩm |
|---|---|---|---|
| 8.1 | `tools/rebuild_unitv2_c2_docs.py` | `.coverage_v2` (cung thực thi của từng test), `cfg.txt`, `junit_c2.xml`, mã test (đọc bằng `ast`) | `bo_test_c2.md/.csv`: đường đi theo số nút CFG, Input và EO cụ thể, mỗi ca chạy là một dòng |
| 8.2 | `tools/gen_per_unit_c2_html_and_reports.py` | `.coverage_v2`, `junit_*.xml`, `c2_coverage_v2.json` | `units_v2/V2-xxx/c2_html/`, `result.json`, `chay_unit.ps1`; `reports/unitv2/tong_hop_unitv2_400.html`, `BANG_TONG_HOP_UNITV2_400.xlsx`, `minh_chung/05_thong_ke_pass_fail.txt` |

Ở bước 8.1, đường đi kiểm thử được dựng từ những cung mà coverage.py đo được khi chạy test, không do người hay AI tự viết.

```powershell
.venv\Scripts\python.exe tools\rebuild_unitv2_c2_docs.py
.venv\Scripts\python.exe tools\gen_per_unit_c2_html_and_reports.py
```

### Bước 9. Kiểm tra tổng thể

| | |
|---|---|
| Công cụ | `tools/verify_unitv2_all5.py` |
| Yêu cầu | Đường đi sai cạnh CFG = 0; nút quyết định thiếu cạnh = 0; tổng 2068 nhánh; EO chung chung = 0; số dòng lệch số ca chạy = 0; tiêu đề còn `CC` = 0; test dùng CSDL thật = 0 |

```powershell
.venv\Scripts\python.exe tools\verify_unitv2_all5.py
```

Kết quả hiện tại:

- Hộp đen: 2487 ca, 2445 Pass, 42 Fail. Cả 42 ca Fail là nghi lỗi mã nguồn, nằm ở 32 unit.
- C2: 1186 ca, tất cả Pass; phủ 2068/2068 nhánh, 400/400 unit đạt 100%.
- Chi tiết các lần sửa lỗi nằm trong [SUA_LOI.md](SUA_LOI.md).

---

## Công cụ cũ, không dùng trong quy trình hiện tại

| Công cụ | Lý do |
|---|---|
| `tools/finalize_unitv2.py` | Từng sinh `bo_test_c2.md`, Excel và HTML. Đã được thay bằng bước 8.1 và 8.2. Chạy lại sẽ ghi đè `bo_test_c2.md` theo định dạng cũ. |
| `tools/build_unitv2_results_and_html.py` | Chỉ còn được bước 8.2 import để đọc tệp JUnit. Không chạy trực tiếp. |
| `tools/gen_official_covpy_html.py` | Từng sinh một HTML coverage chung. Đã được thay bằng HTML riêng cho từng unit ở bước 8.2. |
