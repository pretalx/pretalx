# Kiểm thử Hộp đen hợp nhất — V2-050 (`ProfilePictureWidget.picture_options`)

- **File nguồn:** `src/pretalx/common/forms/widgets.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_050_ProfilePictureWidget_picture_options.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Event_count của từng ảnh | Độ dài chuỗi (bước nhảy 1 ký tự) | mức bình thường giữa vùng hợp lệ | 0, 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Current_picture, User / upload_only, Avatar rỗng.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Current_picture | P1: None; P2: có nhưng has_avatar=False; P3: có avatar, thumbnail có; P4: có avatar, thumbnail None | — |
| User / upload_only | P1: user có, upload_only=False; P2: user None; P3: upload_only=True | — |
| Event_count của từng ảnh | P1: 0; P2: 1; P3: >1 | — |
| Avatar rỗng | P1: avatar khác '' | P2: avatar='' (bị lọc) |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U071-BB-01` | Phân hoạch | current_picture: P1; user / upload_only: P2 | - | ProfilePictureWidget(user=None, current_picture=None) | {'current_picture':None,'other_pictures':[]} | Đúng như kết quả mong đợi | **Pass** |
| `U071-BB-02` | Phân hoạch | current_picture: P2; user / upload_only: P1; event_count của từng ảnh: P1; avatar rỗng: P1 | current_picture có pk=3 nhưng has_avatar=False; upload_only=False; user có 1 ảnh pk=5 (avatar='/m/b.png') không gắn speaker nào | widget.picture_options | current_picture=None; other_pictures=[{'pk':5,'url':'/m/b.png','thumbnail_url':...,'label':'','is_current':False}] | Đúng như kết quả mong đợi | **Pass** |
| `U071-BB-03` | Phân hoạch | current_picture: P3; user / upload_only: P1; event_count của từng ảnh: P2 | current_picture pk=3, avatar.url='/m/a.png', get_avatar_url trả '/m/a_t.png'; user có đúng ảnh pk=3, gắn 1 speaker profile của event 'PyCon' | widget.picture_options | current_picture={'pk':3,'url':'/m/a.png','thumbnail_url':'/m/a_t.png'}; other_pictures=[{'pk':3,...,'label':'PyCon','is_current':True}] | Đúng như kết quả mong đợi | **Pass** |
| `U071-BB-04` | Phân hoạch | current_picture: P4; user / upload_only: P3 | current_picture có avatar url '/m/a.png', get_avatar_url trả None; upload_only=True; user có 2 ảnh | widget.picture_options | current_picture.thumbnail_url='/m/a.png' (fallback url); other_pictures=[] | Đúng như kết quả mong đợi | **Pass** |
| `U071-BB-05` | Phân hoạch | current_picture: P1; user / upload_only: P1; event_count của từng ảnh: P3 | current_picture=None; user có 1 ảnh dùng ở 2 event | widget.picture_options | other_pictures[0]['label']='2 events'; kỳ vọng is_current=False; thực tế is_current=None (biểu thức `None and ...`) [NGHI LỖI nhẹ: kiểu không phải bool] | XFAIL (NGHI LỖI: is_current trả None thay vì False khi current_picture=None) | **XFAIL** |
| `U071-BB-06` | Phân hoạch | avatar rỗng: P2 | current_picture=None; user có ảnh A avatar='' và ảnh B avatar='/m/b.png' | widget.picture_options | other_pictures chỉ có ảnh B (ảnh avatar rỗng bị lọc bởi avatar__gt='') | Đúng như kết quả mong đợi | **Pass** |
| `U071-BB-07` | Biên | event_count=0 | user có ảnh pk=5 không gắn speaker | widget.picture_options | other_pictures[0]['label']='' | Đúng như kết quả mong đợi | **Pass** |
| `U071-BB-08` | Cận biên | event_count=1 | ảnh gắn 1 speaker profile của event 'PyCon' | widget.picture_options | label='PyCon' | Đúng như kết quả mong đợi | **Pass** |
| `U071-BB-09` | Cận biên | event_count=2 | ảnh dùng ở 2 event | widget.picture_options | label='2 events' | Đúng như kết quả mong đợi | **Pass** |
