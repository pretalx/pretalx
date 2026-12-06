# Kiểm thử Hộp đen hợp nhất — V2-293 (`BaseEventExtraLinkFormSet.save_new`)

- **File nguồn:** `src/pretalx/event/interfaces/forms/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_293_BaseEventExtraLinkFormSet_save_new.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Commit | P1: True; P2: False | — |
| Self.role | P1: role hợp lệ của formset (vd 'footer'/'header') | — |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-293-BB-01` | Phân hoạch | commit: P1; self.role: P1 | formset role='footer', form hợp lệ (label='Imprint', url='https://x.org') | save_new(form, commit=True) | Trả về instance có role='footer', pk khác None (đã lưu DB) | Đúng như kết quả mong đợi | **Pass** |
| `V2-293-BB-02` | Phân hoạch | commit: P2; self.role: P1 | như trên | save_new(form, commit=False) | Trả về instance có role='footer', pk is None; DB không thêm bản ghi | Đúng như kết quả mong đợi | **Pass** |
