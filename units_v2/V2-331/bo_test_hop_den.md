# Kiểm thử Hộp đen hợp nhất — V2-331 (`AccessCodeView.get_form_kwargs`)

- **File nguồn:** `src/pretalx/orga/views/cfp.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_331_AccessCodeView_get_form_kwargs.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.request.GET.get("track") | P1: có giá trị khớp một Track trong self.request.event.tracks; P2: không có tham số "track" (None) hoặc chuỗi rỗng "" | P3: có giá trị nhưng không tồn tại Track khớp trong self.request.event.tracks (.first() trả None) |
| Tham số bổ sung từ super().get_form_kwargs() | P1: chưa có key "initial"; P2: đã có key "initial" chứa dữ liệu sẵn | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-331-BB-01` | Phân hoạch | GET["track"]: P1; kwargs: P1 | super().get_form_kwargs() trả {}; event.tracks.filter(pk="5").first() trả track_obj | request.GET = {"track": "5"}; view.get_form_kwargs() | Trả về {"initial": {"tracks": [track_obj]}} | Đúng như kết quả mong đợi | **Pass** |
| `V2-331-BB-02` | Phân hoạch | GET["track"]: P1; kwargs: P2 | super().get_form_kwargs() trả {"initial": {"code": "VIP"}}; event.tracks.filter(pk="5").first() trả track_obj | request.GET = {"track": "5"}; view.get_form_kwargs() | Trả về {"initial": {"code": "VIP", "tracks": [track_obj]}} | Đúng như kết quả mong đợi | **Pass** |
| `V2-331-BB-03` | Phân hoạch | GET["track"]: P2 (None) | super().get_form_kwargs() trả {"foo": "bar"} | request.GET = {}; view.get_form_kwargs() | Trả về {"foo": "bar"}, không gọi event.tracks.filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-331-BB-04` | Phân hoạch | GET["track"]: P2 ("") | super().get_form_kwargs() trả {"foo": "bar"} | request.GET = {"track": ""}; view.get_form_kwargs() | Trả về {"foo": "bar"}, không gọi event.tracks.filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-331-BB-05` | Phân hoạch | GET["track"]: P3 (không tồn tại) | super().get_form_kwargs() trả {}; event.tracks.filter(pk="999").first() trả None | request.GET = {"track": "999"}; view.get_form_kwargs() | Trả về {}, không thêm "initial" | Đúng như kết quả mong đợi | **Pass** |
