# Kiểm thử Hộp đen hợp nhất — V2-382 (`delete_review`)

- **File nguồn:** `src/pretalx/submission/domain/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_382_delete_review.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Danh sách câu trả lời của đánh giá (`review.answers.all()`) | Số lượng phần tử (bước nhảy 1) | 3 câu trả lời | 0 câu trả lời (không thể < 0), 1 câu trả lời, 2 câu trả lời |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Người thực hiện xóa (`person` = `None`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách câu trả lời của đánh giá (`review.answers.all()`) | P1: rỗng `[]`; P2: có ≥ 1 câu trả lời (`Answer`) | — |
| Người thực hiện xóa (`person`) | P1: `None` (mặc định); P2: đối tượng người dùng cụ thể | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-382-BB-01` | Phân hoạch | answers: P1; person: P1 | transaction.atomic được stub; review.answers.all() trả [] | delete_review(review) | Không xóa câu trả lời nào; gọi review.delete(log_kwargs={"person": None, "orga": True}); trả None | Đúng như kết quả mong đợi | **Pass** |
| `V2-382-BB-02` | Phân hoạch | answers: P2; person: P2 | transaction.atomic được stub; review.answers.all() trả [a1, a2] | delete_review(review, person=user) | Gọi a1.delete(skip_log=True), a2.delete(skip_log=True) rồi gọi review.delete(log_kwargs={"person": user, "orga": True}); trả None | Đúng như kết quả mong đợi | **Pass** |
| `V2-382-BB-03` | Biên | số câu trả lời = 0 (không thể < 0) | transaction.atomic được stub | answers=[] | 0 lần gọi answer.delete, 1 lần gọi review.delete | Đúng như kết quả mong đợi | **Pass** |
| `V2-382-BB-04` | Cận biên | số câu trả lời = 1 | transaction.atomic được stub | answers=[a1] | 1 lần gọi a1.delete(skip_log=True), sau đó gọi review.delete | Đúng như kết quả mong đợi | **Pass** |
| `V2-382-BB-05` | Cận biên | số câu trả lời = 2 | transaction.atomic được stub | answers=[a1, a2] | 2 lần gọi delete(skip_log=True) cho a1, a2, sau đó gọi review.delete | Đúng như kết quả mong đợi | **Pass** |
