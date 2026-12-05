# Kiểm thử Hộp đen hợp nhất — V2-060 (`FormSignalMixin.extra_forms`)

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_060_FormSignalMixin_extra_forms.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Signal.send_robust(...) responses | Ngày giờ (bước nhảy 1 giây) | mốc thời gian giữa khoảng hợp lệ | số phần tử responses (0, 1, 2); độ dài response khi là list (0, 1, 2) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Self.extra_forms_signal, Self.request.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.extra_forms_signal | P1: None / "" → trả về []; P2: đường dẫn signal hợp lệ | — |
| Self.request | P1: có request.event; P2: không có request.event (sender=None) | — |
| Signal.send_robust(...) responses | P1: response là list các form → extend; P2: response là đối tượng form đơn truthy → append; P3: response là None/falsy → bỏ qua; P4: response là Exception → bỏ qua | — |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-060-BB-01` | Phân hoạch | signal: P1 | extra_forms_signal=None | view.extra_forms | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-02` | Phân hoạch | signal: P2; request: P1; response: P1 | send_robust trả về [(r1, ["f1", "f2"])] | view.extra_forms | Trả về ["f1", "f2"], sender=request.event | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-03` | Phân hoạch | signal: P2; request: P2; response: P2 | request không có event; send_robust trả về [(r1, "single_form")] | view.extra_forms | Trả về ["single_form"], sender=None | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-04` | Phân hoạch | signal: P2; response: P3 | send_robust trả về [(r1, None)] | view.extra_forms | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-05` | Phân hoạch | signal: P2; response: P4 | send_robust trả về [(r1, RuntimeError("boom")), (r2, "ok_form")] | view.extra_forms | Bỏ qua RuntimeError, trả về ["ok_form"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-06` | Biên | send_robust trả về 0 phần tử ([]) | responses=[] | view.extra_forms | Trả về [] (vòng lặp 0 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-07` | Cận biên | send_robust trả về 1 phần tử | responses=[(r1, "f1")] | view.extra_forms | Trả về ["f1"] (vòng lặp 1 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-08` | Cận biên | send_robust trả về 2 phần tử | responses=[(r1, "f1"), (r2, "f2")] | view.extra_forms | Trả về ["f1", "f2"] (vòng lặp 2 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-09` | Biên | response là list độ dài 0 ([]) | responses=[(r1, [])] | view.extra_forms | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-10` | Cận biên | response là list độ dài 1 (["f1"]) | responses=[(r1, ["f1"])] | view.extra_forms | Trả về ["f1"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-060-BB-11` | Cận biên | response là list độ dài 2 (["f1", "f2"]) | responses=[(r1, ["f1", "f2"])] | view.extra_forms | Trả về ["f1", "f2"] | Đúng như kết quả mong đợi | **Pass** |
