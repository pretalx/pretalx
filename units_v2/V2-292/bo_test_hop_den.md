# Kiểm thử Hộp đen hợp nhất — V2-292 (`BaseEventExtraLinkFormSet.get_queryset`)

- **File nguồn:** `src/pretalx/event/interfaces/forms/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_292_BaseEventExtraLinkFormSet_get_queryset.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self._queryset (trạng thái cache trên self) | P1: chưa có thuộc tính _queryset → truy vấn super().get_queryset().filter(role=self.role) và lưu cache; P2: đã có thuộc tính _queryset → trả về trực tiếp cache, không gọi super().get_queryset() | không có |
| Self.role | P1: giá trị vai trò hợp lệ (ví dụ 'header', 'footer') → truyền vào filter(role=self.role) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-292-BB-01` | Phân hoạch | self._queryset: P1; self.role: P1 | obj chưa có _queryset, obj.role = 'header'; stub BaseInlineFormSet.get_queryset trả về base_qs | obj.get_queryset() | Gọi base_qs.filter(role='header'), gán kết quả vào obj._queryset và trả về kết quả đó | Đúng như kết quả mong đợi | **Pass** |
| `V2-292-BB-02` | Phân hoạch | self._queryset: P2; self.role: P1 | obj đã có obj._queryset = cached_qs, obj.role = 'footer'; stub BaseInlineFormSet.get_queryset theo dõi số lần gọi | obj.get_queryset() | Trả về đúng cached_qs; không gọi BaseInlineFormSet.get_queryset | Đúng như kết quả mong đợi | **Pass** |
