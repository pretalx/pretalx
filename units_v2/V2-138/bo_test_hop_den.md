# Kiểm thử Hộp đen hợp nhất — V2-138 (`BaseCfPStep.get_prev_applicable`)

- **File nguồn:** `src/pretalx/cfp/flow/base.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_138_BaseCfPStep_get_prev_applicable.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Độ dài chuỗi bước trước (self._previous) | Số lượng phần tử (bước nhảy 1) | 3 bước | 0, 1, 2 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Trạng thái khả dụng bước trước (is_applicable), Yêu cầu HTTP (request).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Bước trước (self._previous) | P1: không có thuộc tính hoặc bằng None; P2: có 1 bước trước; P3: có từ 2 bước trước trở lên | Không áp dụng |
| Trạng thái khả dụng bước trước (is_applicable) | P1: bước kế trước khả dụng (True); P2: bước kế trước không khả dụng nhưng bước xa hơn khả dụng; P3: tất cả bước trước đều không khả dụng (False) | Không áp dụng |
| Yêu cầu HTTP (request) | P1: đối tượng yêu cầu hợp lệ truyền vào bước trước | Không áp dụng |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-138-BB-01` | Phân hoạch | _previous: P1 (không có thuộc tính _previous); request: P1 | step = BaseCfPStep(event) chưa gắn _previous | step.get_prev_applicable(request) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-138-BB-02` | Phân hoạch | _previous: P2; is_applicable: P1 (True); request: P1 | step._previous = prev1, prev1.is_applicable(request) -> True | step.get_prev_applicable(request) | Trả về prev1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-138-BB-03` | Phân hoạch | _previous: P3; is_applicable: P2 (prev1 False và prev2 True); request: P1 | step._previous = prev1, prev1._previous = prev2, prev1.is_applicable=False, prev2.is_applicable=True | step.get_prev_applicable(request) | Trả về prev2 | Đúng như kết quả mong đợi | **Pass** |
| `V2-138-BB-04` | Phân hoạch | _previous: P3; is_applicable: P3 (tất cả False); request: P1 | step._previous = prev1, prev1._previous = prev2, cả prev1 và prev2 có is_applicable=False | step.get_prev_applicable(request) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-138-BB-05` | Biên | Độ sâu chuỗi _previous = 0 (_previous = None) | step._previous = None | step.get_prev_applicable(request) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-138-BB-06` | Cận biên | Độ sâu chuỗi _previous = 1 (1 bước trước; khả dụng) | step._previous = s1, s1.is_applicable=True, s1._previous = None | step.get_prev_applicable(request) | Trả về s1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-138-BB-07` | Cận biên | Độ sâu chuỗi _previous = 2 (bước 1 không khả dụng; bước 2 khả dụng) | step._previous = s1 (False), s1._previous = s2 (True) | step.get_prev_applicable(request) | Trả về s2 | Đúng như kết quả mong đợi | **Pass** |
