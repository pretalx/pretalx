# Bộ kiểm thử Hộp đen hợp nhất — V2-331 (`AccessCodeView.get_form_kwargs`)

- **File nguồn:** `src/pretalx/orga/views/cfp.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_331_AccessCodeView_get_form_kwargs.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.request.GET.get("track")`, `kwargs từ super().get_form_kwargs()`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.request.GET.get("track")` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có giá trị khớp một Track trong self.request.event.tracks; P2: không có tham số "track" (None) hoặc chuỗi rỗng "" | P3: có giá trị nhưng không tồn tại Track khớp trong self.request.event.tracks (.first() trả None) | không có biên số – chỉ phân hoạch |
| `kwargs từ super().get_form_kwargs()` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: chưa có key "initial"; P2: đã có key "initial" chứa dữ liệu sẵn | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-331-BB-01` | Phân hoạch | GET["track"]: P1; kwargs: P1 | super().get_form_kwargs() trả {}; event.tracks.filter(pk="5").first() trả track_obj | request.GET = {"track": "5"}; view.get_form_kwargs() | Trả về {"initial": {"tracks": [track_obj]}} | Đúng như kết quả mong đợi | **Pass** |
| `V2-331-BB-02` | Phân hoạch | GET["track"]: P1; kwargs: P2 | super().get_form_kwargs() trả {"initial": {"code": "VIP"}}; event.tracks.filter(pk="5").first() trả track_obj | request.GET = {"track": "5"}; view.get_form_kwargs() | Trả về {"initial": {"code": "VIP", "tracks": [track_obj]}} | Đúng như kết quả mong đợi | **Pass** |
| `V2-331-BB-03` | Phân hoạch | GET["track"]: P2 (None) | super().get_form_kwargs() trả {"foo": "bar"} | request.GET = {}; view.get_form_kwargs() | Trả về {"foo": "bar"}, không gọi event.tracks.filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-331-BB-04` | Phân hoạch | GET["track"]: P2 ("") | super().get_form_kwargs() trả {"foo": "bar"} | request.GET = {"track": ""}; view.get_form_kwargs() | Trả về {"foo": "bar"}, không gọi event.tracks.filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-331-BB-05` | Phân hoạch | GET["track"]: P3 (không tồn tại) | super().get_form_kwargs() trả {}; event.tracks.filter(pk="999").first() trả None | request.GET = {"track": "999"}; view.get_form_kwargs() | Trả về {}, không thêm "initial" | Đúng như kết quả mong đợi | **Pass** |
