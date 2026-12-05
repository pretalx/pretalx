# Trung tâm Báo cáo & Minh chứng Kiểm thử (`reports`)

Thư mục này tập hợp toàn bộ kết quả kiểm kê, đặc tả, thiết kế test case hộp đen / hộp trắng, bảng tổng hợp HTML và minh chứng thực thi cho 400 unit của `pretalx`.

## Danh mục tài liệu

| Thư mục / Tệp | Nội dung |
|---|---|
| [tong_hop_400_unit.html](./tong_hop_400_unit.html) | Trang tổng hợp trực quan 400 unit (tìm kiếm/lọc theo lô, xem số Pass/XFAIL BB, độ phủ C2 WB, mở thẳng prompt/CFG/result của từng unit) |
| [../units/README.md](../units/README.md) | Thư mục hồ sơ riêng cho từng unit `U001`–`U400` (`source.py`, `context.json`, `cfg.txt`, `dac_ta.md`, `prompt_dac_ta.md`, `prompt_hop_den.md`, `prompt_hop_trang.md`, `blackbox_cases.csv`, `whitebox_cases.csv`, `result.json`) |
| [HUONG_DAN_THONG_KE_UNIT.md](./HUONG_DAN_THONG_KE_UNIT.md) | Phương pháp quét Radon 6.0.1 và chọn mẫu 400 unit (`U001`–`U400`) |
| [unit_inventory.csv](./unit_inventory.csv), [unit_inventory.json](./unit_inventory.json) | Danh sách toàn bộ 3.549 callable units và 767 class trong `src/pretalx/` |
| [unit_branch_sample_400.csv](./unit_branch_sample_400.csv), [unit_branch_sample_400.json](./unit_branch_sample_400.json) | Danh sách 400 unit (`CC > 1`) được lấy mẫu phân tầng |
| [dac_ta_400_unit.md](./dac_ta_400_unit.md) | Tài liệu đặc tả hộp đen (Input / Output) cho đủ 400 unit |
| [blackbox/README.md](./blackbox/README.md) | Tổng hợp kiểm thử hộp đen (bảng phân hoạch, bảng test case đã điền đủ `Kết quả thực tế` và `Pass/Fail`, `NHAT_KY_SUA_BANG.md`, 9 lô) |
| [whitebox/README.md](./whitebox/README.md) | Tổng hợp kiểm thử hộp trắng C2 (bảng 400 unit, CFG Mermaid, `test_cases.csv`, `chay_test.ps1`) |
| [whitebox/HUONG_DAN_HOP_TRANG.md](./whitebox/HUONG_DAN_HOP_TRANG.md) | Giải thích công cụ `wb_cfg.py`, `wb_conditions.py`, `wb_probe.py`, `wb_report.py` |
| [minh_chung/README.md](./minh_chung/README.md) | Nhật ký & bằng chứng chạy thực tế (`pytest`, `merge_blackbox.py`, `coverage.py`, `chay_test.ps1`) |
