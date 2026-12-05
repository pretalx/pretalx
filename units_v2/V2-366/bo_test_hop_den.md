# Bộ kiểm thử Hộp đen hợp nhất — V2-366 (`SpeakerInformationForm.__init__`)

- **File nguồn:** `src/pretalx/person/interfaces/forms/information.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_366_SpeakerInformationForm___init.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `event`, `event.has_active_tracks`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `event` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng event hợp lệ (có submission_types, tracks, has_active_tracks) | P2: event=None → AttributeError | không có biên số – chỉ phân hoạch |
| `event.has_active_tracks` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True → giữ "limit_tracks" và gán queryset = event.tracks.all(); P2: False → xóa "limit_tracks" khỏi self.fields | — (kiểu bool) | bool không có biên |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-366-BB-01` | Phân hoạch | event: P1; event.has_active_tracks: P1 | super().__init__ được stub khởi tạo instance và fields (limit_types, limit_tracks) | SpeakerInformationForm(event=event_with_tracks) (has_active_tracks=True) | form.instance.event is event; fields["limit_types"].queryset == types_qs; fields["limit_tracks"].queryset == tracks_qs | Đúng như kết quả mong đợi | **Pass** |
| `V2-366-BB-02` | Phân hoạch | event: P1; event.has_active_tracks: P2 | super().__init__ được stub khởi tạo instance và fields (limit_types, limit_tracks) | SpeakerInformationForm(event=event_no_tracks) (has_active_tracks=False) | form.instance.event is event; fields["limit_types"].queryset == types_qs; "limit_tracks" not in form.fields | Đúng như kết quả mong đợi | **Pass** |
| `V2-366-BB-03` | Phân hoạch | event: P2 | super().__init__ được stub khởi tạo instance và fields | SpeakerInformationForm(event=None) | Ném AttributeError | Đúng như kết quả mong đợi | **Pass** |
