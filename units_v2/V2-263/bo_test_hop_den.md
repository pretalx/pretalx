# Kiểm thử Hộp đen hợp nhất — V2-263 (`ObjectTypeFilter.get_choices`)

- **File nguồn:** `src/pretalx/common/tables/log.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_263_ObjectTypeFilter_get_choices.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Self.event | Độ dài chuỗi (bước nhảy 1 ký tự) | mức bình thường giữa vùng hợp lệ | số lượng `ContentType` trả về: 0 (biên dưới), 1 (cận biên dưới), 2 (cần sắp xếp) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.event | P1: None (falsy) → trả []; P2: event hợp lệ có 0 ContentType trong ActivityLog → trả []; P3: event hợp lệ có nhiều ContentType → danh sách FilterChoice sắp xếp tăng dần theo str(label) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-263-BB-01` | Phân hoạch | self.event: P1 | self.event = None | ObjectTypeFilter.get_choices(fake) | Trả về [] và không truy vấn ActivityLog | Đúng như kết quả mong đợi | **Pass** |
| `V2-263-BB-02` | Phân hoạch | self.event: P2 | self.event = ev, ActivityLog/ContentType trả rỗng [] | ObjectTypeFilter.get_choices(fake) | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-263-BB-03` | Phân hoạch | self.event: P3 | self.event = ev, ContentType gồm id=2 (nhãn "Track") và id=1 (nhãn "Event") | ObjectTypeFilter.get_choices(fake) | [FilterChoice(value="1", label="Event"), FilterChoice(value="2", label="Track")] (đã sắp xếp tăng dần theo nhãn) | Đúng như kết quả mong đợi | **Pass** |
| `V2-263-BB-04` | Biên | số ContentType = 0 (biên dưới) | self.event = ev, ORM trả rỗng [] | ObjectTypeFilter.get_choices(fake) | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-263-BB-05` | Cận biên | số ContentType = 1 (cận biên dưới) | self.event = ev, ORM trả [ct(id=10, label="Room")] | ObjectTypeFilter.get_choices(fake) | [FilterChoice(value="10", label="Room")] | Đúng như kết quả mong đợi | **Pass** |
| `V2-263-BB-06` | Cận biên | số ContentType = 2 (ngược thứ tự nhãn) | self.event = ev, ORM trả [ct(id=5, label="Zeta"), ct(id=3, label="Alpha")] | ObjectTypeFilter.get_choices(fake) | [FilterChoice(value="3", label="Alpha"), FilterChoice(value="5", label="Zeta")] | Đúng như kết quả mong đợi | **Pass** |
