# Kiểm thử Hộp đen hợp nhất — V2-355 (`Anonymise.get_context_data`)

- **File nguồn:** `src/pretalx/orga/views/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_355_Anonymise_get_context_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.next_unanonymised | P1: falsy (None) → submit_buttons có 1 nút (save); P2: truthy (có submission tiếp theo) → submit_buttons có 2 nút (save, next) | không có |
| **tham số bổ sung | P1: rỗng {}; P2: có cặp key-value chuyển tiếp sang super().get_context_data(**kwargs) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-355-BB-01` | Phân hoạch | self.next_unanonymised: P1; **kwargs: P1 | super().get_context_data được stub trả về {} | self.next_unanonymised=None, kwargs={} | context["submit_buttons"] có 1 phần tử: Button(name="action", value="save") | Đúng như kết quả mong đợi | **Pass** |
| `V2-355-BB-02` | Phân hoạch | self.next_unanonymised: P2; **kwargs: P2 | super().get_context_data được stub trả về dict(kwargs) | self.next_unanonymised=SimpleNamespace(pk=7), kwargs={"extra": "val"} | context["extra"] == "val", context["submit_buttons"] có 2 phần tử: save và next (color="secondary", label chứa "Save and go to next unanonymised") | Đúng như kết quả mong đợi | **Pass** |
