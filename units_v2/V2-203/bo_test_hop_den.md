# Kiểm thử Hộp đen hợp nhất — V2-203 (`ScheduleMixin.dispatch`)

- **File nguồn:** `src/pretalx/agenda/views/schedule.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_203_ScheduleMixin_dispatch.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Request.GET.get('version') | Trạng thái / đối tượng (không có biên số) | mức bình thường (xem điều kiện nền) | độ dài version: 0 (''), 1 ('1') |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.GET.get('version') | P1: không có hoặc rỗng (None/'') → gọi super().dispatch; P2: chuỗi khác rỗng và reverse thành công → HttpResponsePermanentRedirect (301) | P3: chuỗi khác rỗng nhưng reverse ném NoReverseMatch → Http404 |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-203-BB-01` | Phân hoạch | version: P1 (không có) | request.GET = {} | view.dispatch(request, event='conf') | Trả về kết quả từ super().dispatch | Đúng như kết quả mong đợi | **Pass** |
| `V2-203-BB-02` | Phân hoạch | version: P2 (có version hợp lệ) | request.GET = {'version': '1.0'}, reverse trả về '/conf/schedule/v/1.0/' | view.dispatch(request, event='conf') | HttpResponsePermanentRedirect (301) tới '/conf/schedule/v/1.0/' | Đúng như kết quả mong đợi | **Pass** |
| `V2-203-BB-03` | Phân hoạch | version: P3 (NoReverseMatch) | request.GET = {'version': 'bad'}, reverse ném NoReverseMatch | view.dispatch(request, event='conf') | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |
| `V2-203-BB-04` | Biên | len(version) = 0 ('') | request.GET = {'version': ''} | view.dispatch(request, event='conf') | Không redirect; trả về kết quả từ super().dispatch | Đúng như kết quả mong đợi | **Pass** |
| `V2-203-BB-05` | Cận biên | len(version) = 1 ('1') | request.GET = {'version': '1'}, reverse trả về '/conf/schedule/v/1/' | view.dispatch(request, event='conf') | HttpResponsePermanentRedirect (301) tới '/conf/schedule/v/1/' | Đúng như kết quả mong đợi | **Pass** |
