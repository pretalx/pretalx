# Kiểm thử Hộp đen hợp nhất — V2-234 (`NamespacedCache.get_many`)

- **File nguồn:** `src/pretalx/common/cache.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_234_NamespacedCache_get_many.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số lượng khóa cần lấy (keys) | Số lượng phần tử (bước nhảy 1) | 3 khóa | 0, 1 (không thể < 0); lặp 2 khóa |

*Các biến còn lại chỉ là trạng thái dữ liệu (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Dữ liệu trong cache (self.cache).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách khóa cần lấy (keys) | P1: danh sách rỗng [] → trả về {}; P2: danh sách có ≥ 1 khóa → gọi cache.get_many với prefix | không có |
| Dữ liệu trong cache (self.cache) | P1: khớp toàn bộ khóa → trả về đủ cặp khóa-giá trị đã bỏ prefix; P2: khớp một phần hoặc không có khóa nào (cache miss) → trả về phần tìm thấy hoặc {} | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-234-BB-01` | Phân hoạch | keys: P1; cache: P2 (rỗng) | cache không có dữ liệu cho khóa rỗng | ns_cache.get_many([]) | Trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-234-BB-02` | Phân hoạch | keys: P2; cache: P1 (hit hết) | cache chứa ns:a -> '1', ns:b -> '2' | ns_cache.get_many(['a', 'b']) | Trả về {'a': '1', 'b': '2'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-234-BB-03` | Phân hoạch | keys: P2; cache: P2 (miss một phần) | cache chỉ chứa ns:a -> '1' (thiếu b) | ns_cache.get_many(['a', 'b']) | Trả về {'a': '1'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-234-BB-04` | Phân hoạch | keys: P2; cache: P2 (miss toàn bộ) | cache không chứa khóa nào trong keys | ns_cache.get_many(['x', 'y']) | Trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-234-BVA-01` | Biên | len(keys) = 0 (vòng lặp 0 lần) | cache rỗng | ns_cache.get_many([]) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-234-BVA-02` | Cận biên | len(keys) = 1 (vòng lặp 1 lần) | cache chứa ns:k1 -> 'v1' | ns_cache.get_many(['k1']) | {'k1': 'v1'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-234-BVA-03` | Cận biên | len(keys) = 2 (vòng lặp 2 lần) | cache chứa ns:k1 -> 'v1', ns:k2 -> 'v2' | ns_cache.get_many(['k1', 'k2']) | {'k1': 'v1', 'k2': 'v2'} | Đúng như kết quả mong đợi | **Pass** |
