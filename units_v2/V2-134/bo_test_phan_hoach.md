# V2-134 · `TeamSerializer.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/serializers/team.py` (dòng 78–99)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_134_TeamSerializer___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``kwargs["context"]["request"]``, ``self.instance``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `kwargs["context"]["request"]` | P1: có `request` có thuộc tính `organiser`; P2: không có `context`/`request` hoặc `request` không có `organiser` | Không áp dụng | không có biên số – chỉ phân hoạch |
| `self.instance` | P1: đối tượng đơn đã lưu (`_state.adding == False`); P2: `None`; P3: `list` (many); P4: đối tượng đơn chưa lưu (`_state.adding == True`) | Không áp dụng | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-134-BB-01 | `request`: P2 (không có `context`); `self.instance`: P2 (`None`) | Các `child_relation.queryset` mang giá trị mặc định ban đầu | `TeamSerializer()` | Tất cả queryset giữ nguyên giá trị mặc định, không gọi `Track.objects.filter` hay `TeamInvite.objects.filter` | Đúng như kết quả mong đợi | Pass |
| V2-134-BB-02 | `request`: P1 (có `organiser`); `self.instance`: P2 (`None`) | `request.organiser` tồn tại | `TeamSerializer(context={"request": request})` | `limit_events`, `limit_tracks`, `invites` được gán queryset theo `request.organiser`; `members` giữ nguyên | Đúng như kết quả mong đợi | Pass |
| V2-134-BB-03 | `request`: P2 (`request` không có `organiser`); `self.instance`: P1 (đã lưu) | `instance._state.adding = False` | `TeamSerializer(instance=inst, context={"request": req_no_orga})` | `limit_events` = `inst.events.all()`, `members` = `inst.members.all()`; `limit_tracks` và `invites` giữ nguyên | Đúng như kết quả mong đợi | Pass |
| V2-134-BB-04 | `request`: P1 (có `organiser`); `self.instance`: P1 (đã lưu) | Cả `request.organiser` và `instance` đã lưu cùng tồn tại | `TeamSerializer(instance=inst, context={"request": request})` | `limit_tracks` & `invites` theo `organiser`; `limit_events` bị ghi đè thành `inst.events.all()`; `members` = `inst.members.all()` | Đúng như kết quả mong đợi | Pass |
| V2-134-BB-05 | `request`: P2; `self.instance`: P3 (`list`) | `instance = [team1, team2]` | `TeamSerializer(instance=[team1, team2])` | Không cập nhật `limit_events` hay `members` | Đúng như kết quả mong đợi | Pass |
| V2-134-BB-06 | `request`: P2; `self.instance`: P4 (`_state.adding=True`) | `instance._state.adding = True` | `TeamSerializer(instance=unsaved_team)` | Không cập nhật `limit_events` hay `members` | Đúng như kết quả mong đợi | Pass |
