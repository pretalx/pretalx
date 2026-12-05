# Kiểm thử Hộp đen hợp nhất — V2-385 (`SubmissionInfoForm.clean_tags`)

- **File nguồn:** `src/pretalx/submission/interfaces/forms/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_385_SubmissionInfoForm_clean_tags.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.cleaned_data.get("tags") | P1: thiếu khóa / None / rỗng []; P2: có >= 1 tag | — |
| Self.instance._state.adding | P1: True (bản ghi mới); P2: False (bản ghi đã lưu) | — |
| Self.instance.tags.filter(is_public=False) | P1: rỗng []; P2: có >= 1 tag nội bộ | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-385-BB-01` | Phân hoạch | cleaned_data: P1; adding: P1 | cleaned_data = {}, adding = True | SubmissionInfoForm.clean_tags(form) | set(), không gọi instance.tags.filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-385-BB-02` | Phân hoạch | cleaned_data: P2; adding: P1 | cleaned_data = {"tags": ["pub1"]}, adding = True | SubmissionInfoForm.clean_tags(form) | {"pub1"}, không gọi instance.tags.filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-385-BB-03` | Phân hoạch | cleaned_data: P1; adding: P2; private tags: P2 | cleaned_data = {"tags": None}, adding = False, filter(is_public=False) trả ["priv1"] | SubmissionInfoForm.clean_tags(form) | {"priv1"} | Đúng như kết quả mong đợi | **Pass** |
| `V2-385-BB-04` | Phân hoạch | cleaned_data: P2; adding: P2; private tags: P1 | cleaned_data = {"tags": ["pub1"]}, adding = False, filter(is_public=False) trả [] | SubmissionInfoForm.clean_tags(form) | {"pub1"} | Đúng như kết quả mong đợi | **Pass** |
| `V2-385-BB-05` | Phân hoạch | cleaned_data: P2; adding: P2; private tags: P2 | cleaned_data = {"tags": ["pub1", "shared"]}, adding = False, filter(is_public=False) trả ["priv1", "shared"] | SubmissionInfoForm.clean_tags(form) | {"pub1", "priv1", "shared"} | Đúng như kết quả mong đợi | **Pass** |
