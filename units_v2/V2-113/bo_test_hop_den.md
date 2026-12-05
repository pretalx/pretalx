# Kiểm thử Hộp đen hợp nhất — V2-113 (`Organiser.clean`)

- **File nguồn:** `src/pretalx/event/models/organiser.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_113_Organiser_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.slug | P1: '' / None (rỗng); P2: chuỗi chữ thường hợp lệ; P3: chuỗi có chữ hoa/hỗn hợp | — |
| Self._state.adding | P1: True (tạo mới); P2: False (cập nhật bản ghi có pk) | — |
| Trạng thái trùng slug trong CSDL | P1: không trùng (exists() == False) | P2: trùng với bản ghi khác (exists() == True → ValidationError) |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-113-BB-01` | Phân hoạch | slug: P1 ('') | org = Organiser(slug='') | org.clean() | Trả về None và không truy vấn Organiser.objects | Đúng như kết quả mong đợi | **Pass** |
| `V2-113-BB-02` | Phân hoạch | slug: P3 ('MyOrg'); adding: P1 (True); trùng: P1 (False) | qs.exists() trả về False | org.clean() | org.slug == 'myorg', không gọi exclude, không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `V2-113-BB-03` | Phân hoạch | slug: P3 ('MyOrg'); adding: P1 (True); trùng: P2 (True) | qs.exists() trả về True | org.clean() | org.slug == 'myorg' và ném ValidationError chứa khóa 'slug' | Đúng như kết quả mong đợi | **Pass** |
| `V2-113-BB-04` | Phân hoạch | slug: P2 ('existing'); adding: P2 (False; pk=10); trùng: P1 (False) | qs.exclude(pk=10).exists() trả về False | org.clean() | Gọi exclude(pk=10), không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `V2-113-BB-05` | Phân hoạch | slug: P2 ('dup'); adding: P2 (False; pk=10); trùng: P2 (True) | qs.exclude(pk=10).exists() trả về True | org.clean() | Gọi exclude(pk=10) và ném ValidationError chứa khóa 'slug' | Đúng như kết quả mong đợi | **Pass** |
