# Kiểm thử Hộp đen hợp nhất — V2-299 (`TrustedPlainMailTextPlaceholder.render_sample`)

- **File nguồn:** `src/pretalx/mail/domain/placeholders.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_299_TrustedPlainMailTextPlaceholder_render_sample.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self._sample | P1: callable nhận event → gọi self._sample(event) và trả về kết quả; P2: giá trị không phải callable (ví dụ chuỗi tĩnh 'Sample text') → trả về trực tiếp self._sample | không có |
| Event | P1: đối tượng Event hợp lệ → được truyền làm đối số cho self._sample(event) khi self._sample là callable | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-299-BB-01` | Phân hoạch | self._sample: P1; event: P1 | self._sample = lambda e: f'Event: {e.name}' | TrustedPlainMailTextPlaceholder.render_sample(obj, event=stub(name='PyCon')) | Event: PyCon | Đúng như kết quả mong đợi | **Pass** |
| `V2-299-BB-02` | Phân hoạch | self._sample: P2; event: P1 | self._sample = 'Static sample' | TrustedPlainMailTextPlaceholder.render_sample(obj, event=stub(name='PyCon')) | Static sample | Đúng như kết quả mong đợi | **Pass** |
