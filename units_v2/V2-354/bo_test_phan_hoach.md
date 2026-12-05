# V2-354 · `SubmissionContent.new_speaker_form` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 608–614)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_354_SubmissionContent_new_speaker_form.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.submission``, ``self.request.method``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.submission` | P1: falsy (`None`) → khởi tạo `AddSpeakerForm`; P2: truthy (có submission) → trả về `None` | không có | không có biên số – chỉ phân hoạch |
| `self.request.method` | P1: `"POST"` → truyền `data=self.request.POST`; P2: khác `"POST"` (ví dụ `"GET"`) → truyền `data=None` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-354-BB-01 | `self.submission`: P1; `self.request.method`: P1 | `AddSpeakerForm` được stub để ghi nhận tham số | `self.submission=None`, `request.method="POST"`, `request.POST={"speaker-email": "a@b.com"}`, `request.event=event` | Trả về kết quả `AddSpeakerForm(data=request.POST, event=event, prefix="speaker")` | Đúng như kết quả mong đợi | Pass |
| V2-354-BB-02 | `self.submission`: P1; `self.request.method`: P2 | `AddSpeakerForm` được stub để ghi nhận tham số | `self.submission=None`, `request.method="GET"`, `request.POST={"ignored": "1"}`, `request.event=event` | Trả về kết quả `AddSpeakerForm(data=None, event=event, prefix="speaker")` | Đúng như kết quả mong đợi | Pass |
| V2-354-BB-03 | `self.submission`: P2 | `AddSpeakerForm` được stub để kiểm tra không bị gọi | `self.submission=SimpleNamespace(pk=1)`, `request.method="POST"`, `request.event=event` | Trả về `None`, không gọi `AddSpeakerForm` | Đúng như kết quả mong đợi | Pass |
