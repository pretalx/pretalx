# Kiểm thử Hộp đen hợp nhất — V2-153 (`CachedFile.build_absolute_url`)

- **File nguồn:** `src/pretalx/common/models/file.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_153_CachedFile_build_absolute_url.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| File_field | P1: truthy và có thuộc tính .url hợp lệ; P2: falsy (None, '') → trả về None; P3: truthy nhưng truy cập .url phát sinh AttributeError hoặc ValueError → trả về None | Không có |
| Request | P1: đối tượng HTTP request có build_absolute_uri(url) → trả về URL tuyệt đối; P2: None → trả về None | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-153-BB-01` | Phân hoạch | file_field: P1; request: P1 | file_field.url = '/media/test.pdf', request có build_absolute_uri | CachedFile.build_absolute_url(file_field, request) | 'https://example.com/media/test.pdf' | Đúng như kết quả mong đợi | **Pass** |
| `V2-153-BB-02` | Phân hoạch | file_field: P2 (None); request: P1 | request hợp lệ | CachedFile.build_absolute_url(None, request) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-153-BB-03` | Phân hoạch | file_field: P2 (''); request: P1 | request hợp lệ | CachedFile.build_absolute_url('', request) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-153-BB-04` | Phân hoạch | file_field: P3 (AttributeError); request: P1 | file_field = object() không có .url | CachedFile.build_absolute_url(file_field, request) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-153-BB-05` | Phân hoạch | file_field: P3 (ValueError); request: P1 | file_field.url ném ValueError | CachedFile.build_absolute_url(file_field, request) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-153-BB-06` | Phân hoạch | file_field: P1; request: P2 (None) | file_field.url = '/media/test.pdf' | CachedFile.build_absolute_url(file_field, None) | None | Đúng như kết quả mong đợi | **Pass** |
