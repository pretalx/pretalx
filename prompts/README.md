# Bộ Prompt và Quy trình Sinh Kiểm thử Đơn vị (400 Unit — pretalx)

Thư mục này lưu **3 mẫu prompt chuẩn dùng chung (master prompt)** và hướng dẫn trích lọc ngữ cảnh cho **400 unit** (`U001`–`U400`) của dự án **pretalx** (Python/Django). Mỗi unit đều đã được tool trích ngữ cảnh tự động sinh riêng bộ hồ sơ và các file prompt đã điền sẵn dữ liệu tại [../units/](file:///E:/Code/kiemthu/pretalx/units/README.md).

## 1. Sơ đồ quy trình tổng thể

```text
[Mã nguồn src/pretalx]
   │
   ├─► (Công cụ tĩnh) Radon: tools/count_testable_units.py + select_branch_units.py
   │      └─► Danh sách 400 unit (reports/unit_branch_sample_400.csv)
   │
   ├─► (Công cụ tĩnh) Trích xuất ngữ cảnh AST: tools/extract_unit_context.py
   │      └─► Chọn đúng thân hàm, lớp chứa, Enum/import/self/lời gọi liên quan; bỏ src/tests
   │          └─► Lưu vào units/Uxxx/source.py & units/Uxxx/context.json
   │
   ├─► [Bước 1: Prompt Đặc tả] (01_prompt_dac_ta_unit.md → units/Uxxx/prompt_dac_ta.md)
   │      └─► Bảng Input / Output của từng unit (units/Uxxx/dac_ta.md & reports/dac_ta_400_unit.md)
   │
   ├─► [Bước 2: Prompt Hộp đen] (02_prompt_hop_den.md → units/Uxxx/prompt_hop_den.md)
   │      ├─► Bảng phân hoạch & giá trị biên (reports/blackbox/theo_lo/phan_hoach/*.csv)
   │      ├─► Bảng test case Uxxx-BB-nn (reports/blackbox/theo_lo/testcase/*.csv & units/Uxxx/blackbox_cases.csv)
   │      └─► Code pytest hộp đen (kiemthu_tests/Unit/blackbox/...)
   │
   ├─► (Công cụ tĩnh) Dựng CFG & trích điều kiện: tools/whitebox/wb_cfg.py + wb_conditions.py
   │      └─► CFG đánh số node START → 1..k → EXIT (units/Uxxx/cfg.txt) & điều kiện con
   │
   ├─► [Bước 3: Prompt Hộp trắng C2] (03_prompt_hop_trang_c2.md → units/Uxxx/prompt_hop_trang.md)
   │      ├─► Đường kiểm thử + Bảng test case Uxxx-WB-nn (units/Uxxx/whitebox_cases.csv)
   │      └─► Code pytest hộp trắng (kiemthu_tests/Unit/whitebox/...)
   │
   └─► (Chạy & Đo phủ) pytest + coverage.py (--cov-branch --cov-context=test) + wb_probe.py
          └─► Điền kết quả thật vào bảng BB, result.json từng unit & reports/tong_hop_400_unit.html
```

## 2. Danh sách tài liệu và script liên quan

| Tệp | Vai trò |
|---|---|
| [00_chon_ngu_canh.md](./00_chon_ngu_canh.md) | Quy tắc phân tích & lọc ngữ cảnh trước khi đưa vào từng prompt (cài đặt tự động trong `tools/extract_unit_context.py`) |
| [01_prompt_dac_ta_unit.md](./01_prompt_dac_ta_unit.md) | Master prompt Bước 1: đọc mã nguồn + ngữ cảnh để viết đặc tả Input/Output |
| [02_prompt_hop_den.md](./02_prompt_hop_den.md) | Master prompt Bước 2: từ đặc tả thiết kế **1 bộ kiểm thử hộp đen hợp nhất (`bo_test_hop_den`)** kết hợp **Phân hoạch lớp tương đương yếu (Weak ECT)** + **Biên mạnh (Robust BVA `{min-, min, min+, nom, max-, max, max+}` với OFAT)** theo Giáo trình Kiểm thử phần mềm (Chương 5), không cấy lỗi |
| [03_prompt_hop_trang_c2.md](./03_prompt_hop_trang_c2.md) | Master prompt Bước 3: từ mã nguồn + CFG đánh số node viết test path và code pytest đạt 100% C2 |
| [tools/extract_unit_context.py](../tools/extract_unit_context.py) | Script dùng `ast` bóc tách ngữ cảnh từng unit và chuyển CFG sang dạng văn bản `START → 1 ... → EXIT` |
| [tools/build_unit_dossiers.py](../tools/build_unit_dossiers.py) | Script ghép ngữ cảnh + đặc tả + CFG vào 3 master prompt để sinh trọn bộ `units/U001..U400/` và `reports/tong_hop_400_unit.html` |
