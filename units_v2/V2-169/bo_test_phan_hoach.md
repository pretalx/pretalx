# V2-169 · `EventForm.clean_custom_domain` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/interfaces/forms/event.py` (dòng 277–291)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_169_EventForm_clean_custom_domain.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.cleaned_data["custom_domain"]` so với `self.initial.get("custom_domain")``, `trạng thái trỏ DNS (`custom_domain_points_to_site`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.cleaned_data["custom_domain"]` so với `self.initial.get("custom_domain")` | P1: không đổi sau chuẩn hóa → trả về `value`, bỏ qua DNS; P2: đổi sang domain mới hợp lệ; P3: xóa domain (đổi sang rỗng/`None`) | P4: đổi sang domain không hợp lệ (`validate_custom_domain` ném `ValidationError`) | không có biên số – chỉ phân hoạch |
| trạng thái trỏ DNS (`custom_domain_points_to_site`) | P1: `True` (đã trỏ tới `SITE_HOST`) → không có cảnh báo; P2: `False` (chưa trỏ tới `SITE_HOST`) → đặt `self.custom_domain_warning` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-169-BB-01 | domain: P1 | `initial={"custom_domain": "https://conf.example.com/"}` | `cleaned_data={"custom_domain": "https://conf.example.com"}` | Trả về `"https://conf.example.com"`, không gọi `validate_custom_domain`, không đặt `custom_domain_warning` | Đúng như kết quả mong đợi | Pass |
| V2-169-BB-02 | domain: P2; DNS: P1 | `initial={}`, `custom_domain_points_to_site` trả về `True` | `cleaned_data={"custom_domain": "https://new.example.com"}` | Trả về `"https://new.example.com"`, không đặt `custom_domain_warning` | Đúng như kết quả mong đợi | Pass |
| V2-169-BB-03 | domain: P2; DNS: P2 | `initial={}`, `custom_domain_points_to_site` trả về `False` | `cleaned_data={"custom_domain": "https://unpointed.example.com"}` | Trả về `"https://unpointed.example.com"`, `self.custom_domain_warning` chứa domain và `settings.SITE_HOST` | Đúng như kết quả mong đợi | Pass |
| V2-169-BB-04 | domain: P3 | `initial={"custom_domain": "https://old.example.com"}` | `cleaned_data={"custom_domain": ""}` | Trả về `""` (hoặc `None` theo normalize), không gọi `custom_domain_points_to_site`, không đặt `custom_domain_warning` | Đúng như kết quả mong đợi | Pass |
| V2-169-BB-05 | domain: P4 | `initial={}`, `validate_custom_domain` ném `ValidationError` | `cleaned_data={"custom_domain": "http://localhost"}` | Ném `ValidationError` | Đúng như kết quả mong đợi | Pass |
