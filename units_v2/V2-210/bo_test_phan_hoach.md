# U314 · `FeedbackWriteSerializer.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/serializers/feedback.py` (dòng 26–30)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U314_FeedbackWriteSerializer___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `self.event`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.event | P1: event có giá trị | P2: None (không có event trong context) | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U314-BB-01 | event: P1 | Event E có 2 talk đã xếp lịch và 2 speaker; talk T2 thuộc event khác | FeedbackWriteSerializer(context={'request': req với event=E}); data={'submission': T2.code, ...} | fields['submission'].queryset == E.talks; fields['speaker'].queryset == E.speakers; is_valid()=False với lỗi ở 'submission' (T2 không thuộc queryset) | Đúng như kết quả mong đợi | Pass |
| U314-BB-02 | event: P2 | Không có request/event trong context | FeedbackWriteSerializer() | Không ném lỗi; queryset của submission/speaker giữ nguyên mặc định | Đúng như kết quả mong đợi | Pass |
