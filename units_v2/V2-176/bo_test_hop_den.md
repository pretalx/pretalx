# Kiểm thử Hộp đen hợp nhất — V2-176 (`TrackView.get_generic_title`)

- **File nguồn:** `src/pretalx/orga/views/cfp.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_176_TrackView_get_generic_title.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-176-BB-01` | Phân hoạch yếu | instance: P1; self.action: P2 | self.action="update" | instance=SimpleNamespace(name="Security") | f"{phrases.submission.track} {phrases.base.quotation_open}Security{phrases.base.quotation_close}" | Đúng như kết quả mong đợi | **Pass** |
| `V2-176-BB-02` | Phân hoạch yếu | instance: P2; self.action: P1 | self.action="create" | instance=None | "New track" (_("New track")) | Đúng như kết quả mong đợi | **Pass** |
| `V2-176-BB-03` | Phân hoạch yếu | instance: P2; self.action: P2 | self.action="list" | instance=None | "Tracks" (_("Tracks")) | Đúng như kết quả mong đợi | **Pass** |
