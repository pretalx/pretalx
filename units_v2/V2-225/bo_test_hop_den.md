# Kiểm thử Hộp đen hợp nhất — V2-225 (`DedraftMixin.get_form_kwargs`)

- **File nguồn:** `src/pretalx/cfp/flow/base.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_225_DedraftMixin_get_form_kwargs.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.dedraft_submission | P1: đối tượng submission truthy → chèn result[self.dedraft_key] = self.dedraft_submission; P2: None / falsy → giữ nguyên result từ lớp cha | — |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-225-BB-01` | Phân hoạch | self.dedraft_submission: P1 (truthy) | super().get_form_kwargs() trả về {"initial": {}}; dedraft_key = "submission"; dedraft_submission = draft_obj | view.get_form_kwargs() | {"initial": {}, "submission": draft_obj} | Đúng như kết quả mong đợi | **Pass** |
| `V2-225-BB-02` | Phân hoạch | self.dedraft_submission: P2 (None) | super().get_form_kwargs() trả về {"initial": {}}; dedraft_key = "submission"; dedraft_submission = None | view.get_form_kwargs() | {"initial": {}} (không có khóa "submission") | Đúng như kết quả mong đợi | **Pass** |
