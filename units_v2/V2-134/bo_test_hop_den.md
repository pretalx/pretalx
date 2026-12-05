# Kiểm thử Hộp đen hợp nhất — V2-134 (`TeamSerializer.__init__`)

- **File nguồn:** `src/pretalx/api/serializers/team.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_134_TeamSerializer___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Tham số bổ sung['context']['request'] | P1: có request có thuộc tính organiser; P2: không có context/request hoặc request không có organiser | Không áp dụng |
| Self.instance | P1: đối tượng đơn đã lưu (_state.adding == False); P2: None; P3: list (many); P4: đối tượng đơn chưa lưu (_state.adding == True) | Không áp dụng |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-134-BB-01` | Phân hoạch | request: P2 (không có context); self.instance: P2 (None) | Các child_relation.queryset mang giá trị mặc định ban đầu | TeamSerializer() | Tất cả queryset giữ nguyên giá trị mặc định, không gọi Track.objects.filter hay TeamInvite.objects.filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-134-BB-02` | Phân hoạch | request: P1 (có organiser); self.instance: P2 (None) | request.organiser tồn tại | TeamSerializer(context={'request': request}) | limit_events, limit_tracks, invites được gán queryset theo request.organiser; members giữ nguyên | Đúng như kết quả mong đợi | **Pass** |
| `V2-134-BB-03` | Phân hoạch | request: P2 (request không có organiser); self.instance: P1 (đã lưu) | instance._state.adding = False | TeamSerializer(instance=inst, context={'request': req_no_orga}) | limit_events = inst.events.all(), members = inst.members.all(); limit_tracks và invites giữ nguyên | Đúng như kết quả mong đợi | **Pass** |
| `V2-134-BB-04` | Phân hoạch | request: P1 (có organiser); self.instance: P1 (đã lưu) | Cả request.organiser và instance đã lưu cùng tồn tại | TeamSerializer(instance=inst, context={'request': request}) | limit_tracks & invites theo organiser; limit_events bị ghi đè thành inst.events.all(); members = inst.members.all() | Đúng như kết quả mong đợi | **Pass** |
| `V2-134-BB-05` | Phân hoạch | request: P2; self.instance: P3 (list) | instance = [team1, team2] | TeamSerializer(instance=[team1, team2]) | Không cập nhật limit_events hay members | Đúng như kết quả mong đợi | **Pass** |
| `V2-134-BB-06` | Phân hoạch | request: P2; self.instance: P4 (_state.adding=True) | instance._state.adding = True | TeamSerializer(instance=unsaved_team) | Không cập nhật limit_events hay members | Đúng như kết quả mong đợi | **Pass** |
