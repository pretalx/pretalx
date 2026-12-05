# Bộ kiểm thử Hộp đen hợp nhất — V2-050 (`ProfilePictureWidget.picture_options`)

- **File nguồn:** `src/pretalx/common/forms/widgets.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_050_ProfilePictureWidget_picture_options.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `Input [self] → event_count của từng ảnh` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `current_picture`, `user / upload_only`, `avatar rỗng`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `current_picture` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: None; P2: có nhưng has_avatar=False; P3: có avatar, thumbnail có; P4: có avatar, thumbnail None | - | Không có biên số – chỉ phân hoạch |
| `user / upload_only` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: user có, upload_only=False; P2: user None; P3: upload_only=True | - | Không có biên số – chỉ phân hoạch |
| `Input [self] → event_count của từng ảnh` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: 0; P2: 1; P3: >1 | - | 0, 1, 2 |
| `avatar rỗng` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: avatar khác '' | P2: avatar='' (bị lọc) | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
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
