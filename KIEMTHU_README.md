# Kiểm thử Đơn vị 400 Unit — pretalx

Tài liệu dẫn hướng nhanh trên GitHub cho phần **Kiểm thử Đơn vị (400 unit: `U001`–`U400`)**, tách biệt hoàn toàn khỏi bộ test gốc `src/tests/`.

## 1. Cấu trúc các thành phần chính

- [`kiemthu_tests/`](kiemthu_tests/README.md): Mã nguồn test `pytest` được tổ chức theo **4 bộ test theo kỹ thuật**, mỗi unit 1 file riêng:
  - [`kiemthu_tests/Unit/bo_test_phan_hoach/`](kiemthu_tests/Unit/bo_test_phan_hoach/): 400 unit (`1.830 passed, 80 xfailed`)
  - [`kiemthu_tests/Unit/bo_test_bien/`](kiemthu_tests/Unit/bo_test_bien/): 212 unit có biên (`308 passed, 5 xfailed`)
  - [`kiemthu_tests/Unit/bo_test_can_bien/`](kiemthu_tests/Unit/bo_test_can_bien/): 212 unit có cận biên (`392 passed, 12 xfailed`)
  - [`kiemthu_tests/Unit/bo_test_c2/`](kiemthu_tests/Unit/bo_test_c2/): 400 unit phủ nhánh C2 (`1.217 passed`, `2.636/2.636` nhánh = `100.0%`)
- [`units/`](units/README.md): Hồ sơ riêng cho từng unit **`U001`–`U400`**, mỗi thư mục gồm:
  - `source.py`, `context.json` (ngữ cảnh AST), `cfg.txt` (CFG đánh số node `START → 1..k → EXIT`), `dac_ta.md`
  - `prompt_dac_ta.md`, `prompt_hop_den.md`, `prompt_hop_trang.md` (3 prompt đầy đủ đã nạp ngữ cảnh thật)
  - `bo_test_phan_hoach.csv`, `bo_test_bien.csv` (nếu có), `bo_test_can_bien.csv` (nếu có), `bo_test_c2.csv`
  - `chay_unit.ps1` (chạy đủ 4 bộ test và đo C2 cho riêng unit đó) & `result.json`
- [`prompts/`](prompts/README.md): Quy tắc trích lọc ngữ cảnh (`00_chon_ngu_canh.md`) và **3 Master Prompt** chuẩn (`01_prompt_dac_ta_unit.md`, `02_prompt_hop_den.md`, `03_prompt_hop_trang_c2.md`).
- [`tools/`](tools/): Script thống kê Radon, lọc ngữ cảnh AST (`extract_unit_context.py`), tách test theo kỹ thuật (`split_tests_by_suite.py`), điền kết quả hộp đen (`fill_blackbox_results.py`), dựng hồ sơ 400 unit (`build_unit_dossiers.py`) và bộ công cụ C2 (`tools/whitebox/`).
- [`reports/`](reports/README.md):
  - Tổng hợp HTML: [`reports/tong_hop_400_unit.html`](reports/tong_hop_400_unit.html)
  - Đặc tả 400 unit: [`reports/dac_ta_400_unit.md`](reports/dac_ta_400_unit.md)
  - Hộp đen: [`reports/blackbox/README.md`](reports/blackbox/README.md) (`2.627` TC — `2.530 Pass`, `97 XFAIL [NGHI LỖI]`, `0 Failed`)
  - Hộp trắng C2: [`reports/whitebox/README.md`](reports/whitebox/README.md) (`2.636/2.636` nhánh C2 = `100.0%` trên `340` unit có nhánh; `60` unit N/A; `991` TC đã chọn)
  - Minh chứng chạy thật: [`reports/minh_chung/README.md`](reports/minh_chung/README.md)
