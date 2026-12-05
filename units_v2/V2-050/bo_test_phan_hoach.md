# U071 · `ProfilePictureWidget.picture_options` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 700–745)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U071_ProfilePictureWidget_picture_options.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `Input [self] → event_count của từng ảnh`, `current_picture`, `user / upload_only`, `avatar rỗng`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`Input [self] → event_count của từng ảnh`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| current_picture | P1: None; P2: có nhưng has_avatar=False; P3: có avatar, thumbnail có; P4: có avatar, thumbnail None | - | không có biên số – chỉ phân hoạch |
| user / upload_only | P1: user có, upload_only=False; P2: user None; P3: upload_only=True | - | không có biên số – chỉ phân hoạch |
| Input [self] → event_count của từng ảnh | P1: 0; P2: 1; P3: >1 | - | 0, 1, 2 |
| avatar rỗng | P1: avatar khác '' | P2: avatar='' (bị lọc) | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U071-BB-01 | current_picture: P1; user / upload_only: P2 | - | ProfilePictureWidget(user=None, current_picture=None) | {'current_picture':None,'other_pictures':[]} | Đúng như kết quả mong đợi | Pass |
| U071-BB-02 | current_picture: P2; user / upload_only: P1; event_count của từng ảnh: P1; avatar rỗng: P1 | current_picture có pk=3 nhưng has_avatar=False; upload_only=False; user có 1 ảnh pk=5 (avatar='/m/b.png') không gắn speaker nào | widget.picture_options | current_picture=None; other_pictures=[{'pk':5,'url':'/m/b.png','thumbnail_url':...,'label':'','is_current':False}] | Đúng như kết quả mong đợi | Pass |
| U071-BB-03 | current_picture: P3; user / upload_only: P1; event_count của từng ảnh: P2 | current_picture pk=3, avatar.url='/m/a.png', get_avatar_url trả '/m/a_t.png'; user có đúng ảnh pk=3, gắn 1 speaker profile của event 'PyCon' | widget.picture_options | current_picture={'pk':3,'url':'/m/a.png','thumbnail_url':'/m/a_t.png'}; other_pictures=[{'pk':3,...,'label':'PyCon','is_current':True}] | Đúng như kết quả mong đợi | Pass |
| U071-BB-04 | current_picture: P4; user / upload_only: P3 | current_picture có avatar url '/m/a.png', get_avatar_url trả None; upload_only=True; user có 2 ảnh | widget.picture_options | current_picture.thumbnail_url='/m/a.png' (fallback url); other_pictures=[] | Đúng như kết quả mong đợi | Pass |
| U071-BB-05 | current_picture: P1; user / upload_only: P1; event_count của từng ảnh: P3 | current_picture=None; user có 1 ảnh dùng ở 2 event | widget.picture_options | other_pictures[0]['label']='2 events'; kỳ vọng is_current=False; thực tế is_current=None (biểu thức `None and ...`) [NGHI LỖI nhẹ: kiểu không phải bool] | XFAIL (NGHI LỖI: is_current trả None thay vì False khi current_picture=None) | XFAIL |
| U071-BB-06 | avatar rỗng: P2 | current_picture=None; user có ảnh A avatar='' và ảnh B avatar='/m/b.png' | widget.picture_options | other_pictures chỉ có ảnh B (ảnh avatar rỗng bị lọc bởi avatar__gt='') | Đúng như kết quả mong đợi | Pass |
