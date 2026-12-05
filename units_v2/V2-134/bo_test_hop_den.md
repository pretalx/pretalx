# Bộ kiểm thử Hộp đen hợp nhất — V2-134 (`TeamSerializer.__init__`)

- **File nguồn:** `src/pretalx/api/serializers/team.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_134_TeamSerializer___init.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `kwargs['context']['request']`, `self.instance`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `kwargs['context']['request']` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có request có thuộc tính organiser; P2: không có context/request hoặc request không có organiser | Không áp dụng | không có biên số – chỉ phân hoạch |
| `self.instance` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng đơn đã lưu (_state.adding == False); P2: None; P3: list (many); P4: đối tượng đơn chưa lưu (_state.adding == True) | Không áp dụng | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-134-BB-01` | Phân hoạch | request: P2 (không có context); self.instance: P2 (None) | Các child_relation.queryset mang giá trị mặc định ban đầu | TeamSerializer() | Tất cả queryset giữ nguyên giá trị mặc định, không gọi Track.objects.filter hay TeamInvite.objects.filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-134-BB-02` | Phân hoạch | request: P1 (có organiser); self.instance: P2 (None) | request.organiser tồn tại | TeamSerializer(context={'request': request}) | limit_events, limit_tracks, invites được gán queryset theo request.organiser; members giữ nguyên | Đúng như kết quả mong đợi | **Pass** |
| `V2-134-BB-03` | Phân hoạch | request: P2 (request không có organiser); self.instance: P1 (đã lưu) | instance._state.adding = False | TeamSerializer(instance=inst, context={'request': req_no_orga}) | limit_events = inst.events.all(), members = inst.members.all(); limit_tracks và invites giữ nguyên | Đúng như kết quả mong đợi | **Pass** |
| `V2-134-BB-04` | Phân hoạch | request: P1 (có organiser); self.instance: P1 (đã lưu) | Cả request.organiser và instance đã lưu cùng tồn tại | TeamSerializer(instance=inst, context={'request': request}) | limit_tracks & invites theo organiser; limit_events bị ghi đè thành inst.events.all(); members = inst.members.all() | Đúng như kết quả mong đợi | **Pass** |
| `V2-134-BB-05` | Phân hoạch | request: P2; self.instance: P3 (list) | instance = [team1, team2] | TeamSerializer(instance=[team1, team2]) | Không cập nhật limit_events hay members | Đúng như kết quả mong đợi | **Pass** |
| `V2-134-BB-06` | Phân hoạch | request: P2; self.instance: P4 (_state.adding=True) | instance._state.adding = True | TeamSerializer(instance=unsaved_team) | Không cập nhật limit_events hay members | Đúng như kết quả mong đợi | **Pass** |
