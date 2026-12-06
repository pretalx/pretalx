# Kiểm thử Hộp đen hợp nhất — V2-050 (`ProfilePictureWidget.picture_options`)

- **File nguồn:** `src/pretalx/common/forms/widgets.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_050_ProfilePictureWidget_picture_options.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số sự kiện dùng ảnh (event_count) | Số lượng phần tử (bước nhảy 1) | 1 sự kiện | 0, 1, 2 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Ảnh hiện tại (current_picture), Người dùng (user), Chế độ chỉ tải lên (upload_only), Tệp ảnh đại diện trong CSDL (avatar).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Ảnh hiện tại (current_picture) | P1: None; P2: có nhưng has_avatar=False; P3: có avatar và có thumbnail; P4: có avatar nhưng thumbnail None | — |
| Người dùng (user) | P1: có người dùng; P2: None | — |
| Chế độ chỉ tải lên (upload_only) | P1: False (tải danh sách ảnh khác); P2: True (không tải danh sách ảnh khác) | — |
| Số sự kiện dùng ảnh (event_count) | P1: 0 sự kiện; P2: 1 sự kiện; P3: > 1 sự kiện | — |
| Tệp ảnh đại diện trong CSDL (avatar) | P1: avatar khác rỗng | P2: avatar rỗng '' (bị lọc bỏ) |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-050-BB-01` | Phân hoạch | current_picture: P1; user: P2 | - | ProfilePictureWidget(user=None, current_picture=None) | {'current_picture':None,'other_pictures':[]} | Đúng như kết quả mong đợi | **Pass** |
| `V2-050-BB-02` | Phân hoạch | current_picture: P2; user: P1; upload_only: P1; event_count: P1; avatar: P1 | current_picture có pk=3 nhưng has_avatar=False; upload_only=False; user có 1 ảnh pk=5 (avatar='/m/b.png') không gắn speaker nào | widget.picture_options | current_picture=None; other_pictures=[{'pk':5,'url':'/m/b.png','thumbnail_url':...,'label':'','is_current':False}] | Đúng như kết quả mong đợi | **Pass** |
| `V2-050-BB-03` | Phân hoạch | current_picture: P3; user: P1; upload_only: P1; event_count: P2 | current_picture pk=3, avatar.url='/m/a.png', get_avatar_url trả '/m/a_t.png'; user có đúng ảnh pk=3, gắn 1 speaker profile của event 'PyCon' | widget.picture_options | current_picture={'pk':3,'url':'/m/a.png','thumbnail_url':'/m/a_t.png'}; other_pictures=[{'pk':3,...,'label':'PyCon','is_current':True}] | Đúng như kết quả mong đợi | **Pass** |
| `V2-050-BB-04` | Phân hoạch | current_picture: P4; user: P1; upload_only: P2 | current_picture có avatar url '/m/a.png', get_avatar_url trả None; upload_only=True; user có 2 ảnh | widget.picture_options | current_picture.thumbnail_url='/m/a.png' (fallback url); other_pictures=[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-050-BB-05` | Phân hoạch | current_picture: P1; user: P1; upload_only: P1; event_count: P3 | current_picture=None; user có 1 ảnh dùng ở 2 event | widget.picture_options | other_pictures[0]['label']='2 events'; kỳ vọng is_current=False; thực tế is_current=None (biểu thức `None and ...`) [NGHI LỖI nhẹ: kiểu không phải bool] | Fail (NGHI LỖI: is_current trả None thay vì False khi current_picture=None) | **Fail** |
| `V2-050-BB-06` | Phân hoạch | avatar: P2 | current_picture=None; user có ảnh A avatar='' và ảnh B avatar='/m/b.png' | widget.picture_options | other_pictures chỉ có ảnh B (ảnh avatar rỗng bị lọc bởi avatar__gt='') | Đúng như kết quả mong đợi | **Pass** |
| `V2-050-BB-07` | Biên | event_count = 0 | user có ảnh pk=5 không gắn speaker | widget.picture_options | other_pictures[0]['label']='' | Đúng như kết quả mong đợi | **Pass** |
| `V2-050-BB-08` | Cận biên | event_count = 1 | ảnh gắn 1 speaker profile của event 'PyCon' | widget.picture_options | label='PyCon' | Đúng như kết quả mong đợi | **Pass** |
| `V2-050-BB-09` | Cận biên | event_count = 2 | ảnh dùng ở 2 event | widget.picture_options | label='2 events' | Đúng như kết quả mong đợi | **Pass** |
