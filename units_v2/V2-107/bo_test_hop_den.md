# Kiểm thử Hộp đen hợp nhất — V2-107 (`copy_table_exports`)

- **File nguồn:** `src/pretalx/common/receivers.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_107_copy_table_exports.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Danh sách TableExport của source | Số lượng phần tử (bước nhảy 1) | 3 TableExport | số TableExport: 0 (biên, không thể < 0), 1, 2 (cận biên) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Slug sự kiện nguồn (other).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Slug sự kiện nguồn (other) | P1: không khớp Event nào (source is None); P2: khớp 1 Event (không phân biệt hoa thường) | — |
| Danh sách TableExport của source | P1: rỗng []; P2: có bản ghi với columns và ordering và filters đầy đủ; P3: có bản ghi với columns và ordering và filters là None | — |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-107-BB-01` | Phân hoạch | other: P1 (source is None) | Event.objects.filter(...).first() trả về None | copy_table_exports(sender=target, other='missing', ...) | Trả về None; không truy vấn TableExport và không gọi _option_map | Đúng như kết quả mong đợi | **Pass** |
| `V2-107-BB-02` | Phân hoạch | other: P2; exports: P1 ([]) | source tồn tại; TableExport.objects.filter(event=source) trả về [] | copy_table_exports(sender=target, other='SRC', ...) | Trả về None; không gọi _option_map và không lưu bản ghi nào | Đúng như kết quả mong đợi | **Pass** |
| `V2-107-BB-03` | Phân hoạch | other: P2; exports: P2 (dữ liệu đầy đủ) | 1 TableExport với pk=5, columns=['q_1'], ordering=['-q_1'], filters={'track': [1]} | copy_table_exports(sender=target, other='src', ...) | export.pk is None, export.event is target, columns/ordering/filters được remap đúng và gọi export.save() 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-107-BB-04` | Phân hoạch | other: P2; exports: P3 (None fields) | 1 TableExport có columns=None, ordering=None, filters=None | copy_table_exports(sender=target, other='src', ...) | Truyền [] cho remap_columns và {} cho remap_filters; export.save() được gọi 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-107-BVA-01` | Biên | len(exports) = 0 | source tồn tại; exports = [] | copy_table_exports(sender=target, other='src', ...) | Thoát sớm; save() gọi 0 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-107-BVA-02` | Cận biên | len(exports) = 1 | source tồn tại; exports = [exp1] | copy_table_exports(sender=target, other='src', ...) | Vòng lặp 1 lần; exp1.pk is None, exp1.event is target, exp1.save() gọi 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-107-BVA-03` | Cận biên | len(exports) = 2 | source tồn tại; exports = [exp1, exp2] | copy_table_exports(sender=target, other='src', ...) | Vòng lặp 2 lần; cả exp1 và exp2 đều có pk=None, event=target và được save() | Đúng như kết quả mong đợi | **Pass** |
