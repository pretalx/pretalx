# V2-331 · `AccessCodeView.get_form_kwargs` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 776–783)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_331_AccessCodeView_get_form_kwargs.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.request.GET.get("track")``, ``kwargs` từ `super().get_form_kwargs()``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.request.GET.get("track")` | P1: có giá trị khớp một `Track` trong `self.request.event.tracks`; P2: không có tham số `"track"` (`None`) hoặc chuỗi rỗng `""` | P3: có giá trị nhưng không tồn tại `Track` khớp trong `self.request.event.tracks` (`.first()` trả `None`) | không có biên số – chỉ phân hoạch |
| `kwargs` từ `super().get_form_kwargs()` | P1: chưa có key `"initial"`; P2: đã có key `"initial"` chứa dữ liệu sẵn | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-331-BB-01 | `GET["track"]`: P1; `kwargs`: P1 | `super().get_form_kwargs()` trả `{}`; `event.tracks.filter(pk="5").first()` trả `track_obj` | `request.GET = {"track": "5"}`; `view.get_form_kwargs()` | Trả về `{"initial": {"tracks": [track_obj]}}` | Đúng như kết quả mong đợi | Pass |
| V2-331-BB-02 | `GET["track"]`: P1; `kwargs`: P2 | `super().get_form_kwargs()` trả `{"initial": {"code": "VIP"}}`; `event.tracks.filter(pk="5").first()` trả `track_obj` | `request.GET = {"track": "5"}`; `view.get_form_kwargs()` | Trả về `{"initial": {"code": "VIP", "tracks": [track_obj]}}` | Đúng như kết quả mong đợi | Pass |
| V2-331-BB-03 | `GET["track"]`: P2 (`None`) | `super().get_form_kwargs()` trả `{"foo": "bar"}` | `request.GET = {}`; `view.get_form_kwargs()` | Trả về `{"foo": "bar"}`, không gọi `event.tracks.filter` | Đúng như kết quả mong đợi | Pass |
| V2-331-BB-04 | `GET["track"]`: P2 (`""`) | `super().get_form_kwargs()` trả `{"foo": "bar"}` | `request.GET = {"track": ""}`; `view.get_form_kwargs()` | Trả về `{"foo": "bar"}`, không gọi `event.tracks.filter` | Đúng như kết quả mong đợi | Pass |
| V2-331-BB-05 | `GET["track"]`: P3 (không tồn tại) | `super().get_form_kwargs()` trả `{}`; `event.tracks.filter(pk="999").first()` trả `None` | `request.GET = {"track": "999"}`; `view.get_form_kwargs()` | Trả về `{}`, không thêm `"initial"` | Đúng như kết quả mong đợi | Pass |
