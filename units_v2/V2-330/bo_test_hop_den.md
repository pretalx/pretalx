# Kiểm thử Hộp đen hợp nhất — V2-330 (`AccessCodeView.get_context_data`)

- **File nguồn:** `src/pretalx/orga/views/cfp.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_330_AccessCodeView_get_context_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số bài nộp khác nháp dùng mã truy cập (self.object.submissions) | Số lượng phần tử (bước nhảy 1) | 2 bài nộp | 0 bài nộp (rỗng, không thể < 0); 1 bài nộp |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Hành động của trang (self.action), Trạng thái bài nộp dùng mã (state).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Hành động của trang (self.action) | P1: xem chi tiết hoặc chỉnh sửa ('detail' hoặc 'update'); P2: hành động khác ('list' hoặc 'create') | Không có |
| Trạng thái bài nộp dùng mã (state) | P1: khác bản nháp (được hiển thị); P2: bản nháp DRAFT (bị loại) | Không có |
| Số bài nộp dùng mã truy cập (submissions) | P1: rỗng (0 bài nộp); P2: có ít nhất 1 bài nộp (>= 1 bài) | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-330-BB-01` | Phân hoạch | self.action: P1; state của submission dùng access code: P1 | access code AC dùng bởi S1, S3 (submitted) | GET chi tiết AC (action update, vì detail_is_update=True) | context['submissions'] chứa S1 và S3 | Đúng như kết quả mong đợi | **Pass** |
| `V2-330-BB-02` | Phân hoạch | state của submission dùng access code: P2 | AC chỉ dùng bởi S2 (draft); action update | GET trang sửa AC | context['submissions'] có mặt nhưng không chứa S2 (rỗng) | Đúng như kết quả mong đợi | **Pass** |
| `V2-330-BB-03` | Phân hoạch | self.action: P2 | action list | GET danh sách access code | 'submissions' không có trong context | Đúng như kết quả mong đợi | **Pass** |
| `V2-330-BB-04` | Biên | số submission: 0 | AC chưa được dùng | GET chi tiết AC (action update) | context['submissions'] rỗng | Đúng như kết quả mong đợi | **Pass** |
| `V2-330-BB-05` | Cận biên | số submission: 1 | AC dùng bởi đúng S1 (submitted) | GET chi tiết AC (action update) | context['submissions'] chỉ chứa S1 | Đúng như kết quả mong đợi | **Pass** |
