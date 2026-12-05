# Kiểm thử Đơn vị 400 Unit — pretalx

Tài liệu dẫn hướng nhanh trên GitHub cho phần **Kiểm thử Đơn vị (400 unit: `U001`–`U400`)**, tách biệt hoàn toàn khỏi bộ test gốc `src/tests/`.

## 1. Cấu trúc các thành phần chính

- [`prompts/`](prompts/README.md): Quy tắc trích lọc ngữ cảnh (`00_chon_ngu_canh.md`) và **3 Master Prompt** chuẩn (`01_prompt_dac_ta_unit.md`, `02_prompt_hop_den.md`, `03_prompt_hop_trang_c2.md`).
- [`units/`](units/README.md): Hồ sơ riêng cho từng unit **`U001`–`U400`**, mỗi thư mục gồm:
  - `source.py` (mã nguồn gốc có số dòng)
  - `context.json` (ngữ cảnh trích xuất bằng AST)
  - `cfg.txt` (CFG đánh số node `START → 1..k → EXIT` từ `wb_cfg.py` và bảng điều kiện con nếu `C2 = N/A`)
  - `dac_ta.md` (đặc tả Input/Output)
  - `prompt_dac_ta.md`, `prompt_hop_den.md`, `prompt_hop_trang.md` (3 prompt đầy đủ đã nạp ngữ cảnh thật)
  - `blackbox_cases.csv`, `whitebox_cases.csv`, `result.json`
- [`kiemthu_tests/`](kiemthu_tests/README.md): Mã nguồn test `pytest` độc lập (`Unit/blackbox/` và `Unit/whitebox/`).
- [`tools/`](tools/): Script thống kê Radon, lọc ngữ cảnh AST (`extract_unit_context.py`), điền kết quả hộp đen (`fill_blackbox_results.py`), dựng hồ sơ 400 unit (`build_unit_dossiers.py`) và bộ công cụ C2 (`tools/whitebox/`).
- [`reports/`](reports/README.md):
  - Tổng hợp HTML: [`reports/tong_hop_400_unit.html`](reports/tong_hop_400_unit.html)
  - Đặc tả 400 unit: [`reports/dac_ta_400_unit.md`](reports/dac_ta_400_unit.md)
  - Hộp đen: [`reports/blackbox/README.md`](reports/blackbox/README.md) (`2.627` TC — `2.530 Pass`, `97 XFAIL [NGHI LỖI]`, `0 Failed`)
  - Hộp trắng C2: [`reports/whitebox/README.md`](reports/whitebox/README.md) (`2.636/2.636` nhánh C2 = `100.0%` trên `340` unit có nhánh; `60` unit N/A; `991` TC đã chọn)
  - Minh chứng chạy thật: [`reports/minh_chung/README.md`](reports/minh_chung/README.md)
