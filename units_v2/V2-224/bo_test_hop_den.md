# Kiểm thử Hộp đen hợp nhất — V2-224 (`BaseCfPStep.get_prev_url`)

- **File nguồn:** `src/pretalx/cfp/flow/base.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_224_BaseCfPStep_get_prev_url.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.get_prev_applicable(request) (bước trước khả dụng với request) | P1: tồn tại bước trước (prev truthy) → trả về prev.get_step_url(request, query={"draft": False}); P2: không có bước trước (prev là None) → trả về None | — |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-224-BB-01` | Phân hoạch | prev: P1 (có bước trước) | self.get_prev_applicable(request) trả về prev với get_step_url trả về "/demo/submit/info/?draft=False" | get_prev_url(request) | Trả về "/demo/submit/info/?draft=False" và gọi prev.get_step_url(request, query={"draft": False}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-224-BB-02` | Phân hoạch | prev: P2 (không có bước trước) | self.get_prev_applicable(request) trả về None | get_prev_url(request) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
