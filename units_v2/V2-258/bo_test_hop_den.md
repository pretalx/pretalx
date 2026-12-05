# Kiểm thử Hộp đen hợp nhất — V2-258 (`ActionsColumn.__init__`)

- **File nguồn:** `src/pretalx/common/tables/columns.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_258_ActionsColumn___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Actions | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | số lượng khóa trong `actions`: 0 (biên dưới), 1 (cận biên dưới), 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Tham số bổ sung (exclude_from_export).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Actions | P1: dict rỗng {} → self.actions = {}; P2: dict có khóa thuộc default_actions → gộp bản sao mặc định với value; P3: dict có khóa mới không thuộc default_actions → lưu trực tiếp value | P4: None (giá trị mặc định trong signature nhưng gây AttributeError khi gọi actions.items()) |
| Tham số bổ sung (exclude_from_export) | P1: không truyền exclude_from_export → mặc định True; P2: truyền exclude_from_export=False → giữ nguyên False | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-258-BB-01` | Phân hoạch | actions: P1; kwargs: P1 | ActionsColumn mặc định | ActionsColumn(actions={}) | col.orderable is False, col.exclude_from_export is True, col.actions == {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-258-BB-02` | Phân hoạch | actions: P2; kwargs: P1 | default_actions có khóa "copy" | ActionsColumn(actions={"copy": {"url": "urls.custom", "icon": "link"}}) | col.actions["copy"] kế thừa thuộc tính của default_actions["copy"] và ghi đè url, icon; default_actions["copy"] gốc không bị sửa | Đúng như kết quả mong đợi | **Pass** |
| `V2-258-BB-03` | Phân hoạch | actions: P3; kwargs: P2 | default_actions không có khóa "archive" | ActionsColumn(actions={"archive": {"icon": "archive", "url": "urls.archive"}}, exclude_from_export=False) | col.exclude_from_export is False, col.orderable is False, col.actions == {"archive": {"icon": "archive", "url": "urls.archive"}} | Đúng như kết quả mong đợi | **Pass** |
| `V2-258-BB-04` | Phân hoạch | actions: P4 (None mặc định) | Không truyền actions | ActionsColumn() | Mong đợi khởi tạo col.actions == {}; thực tế ném AttributeError [NGHI LỖI: tham số mặc định actions=None nhưng không kiểm tra None trước khi gọi actions.items()] | XFAIL (NGHI LỖI: actions=None gây AttributeError) | **XFAIL** |
| `V2-258-BB-05` | Biên | len(actions) = 0 (biên dưới vòng lặp) | ActionsColumn mặc định | ActionsColumn(actions={}) | col.actions == {} và col.orderable is False | Đúng như kết quả mong đợi | **Pass** |
| `V2-258-BB-06` | Cận biên | len(actions) = 1 (cận biên dưới, 1 khóa) | ActionsColumn mặc định | ActionsColumn(actions={"send": {"url": "urls.mail"}}) | len(col.actions) == 1, col.actions["send"]["url"] == "urls.mail", giữ nguyên icon="envelope" từ default_actions | Đúng như kết quả mong đợi | **Pass** |
| `V2-258-BB-07` | Cận biên | len(actions) = 2 (vòng lặp 2 phần tử) | ActionsColumn mặc định | ActionsColumn(actions={"copy": {"color": "primary"}, "custom": {"icon": "star"}}) | len(col.actions) == 2, có cả khóa "copy" đã gộp và khóa "custom" mới | Đúng như kết quả mong đợi | **Pass** |
