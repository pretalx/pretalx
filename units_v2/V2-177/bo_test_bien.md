# V2-177 · `DashboardEventListView.get_context_data` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/dashboard.py` (dòng 78–88)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_177_DashboardEventListView_get_context_data.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.queryset` (phân loại theo `event.date_to` so với `now().date()`)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``self.request.user``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.queryset` (phân loại theo `event.date_to` so với `now().date()`)` | date (YYYY-MM-DD) (`ε = 1 ngày`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `event.date_to`: `today - 1 ngày`, `today`, `today + 1 ngày`; số phần tử `queryset`: 0, 1, 2 | Xét biên mạnh (OFAT) |
| ``self.request.user`` | int / miền có thứ tự | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-177-BB-05 | Biên | `event.date_to == today` (`2026-06-15`) | `now().date() == 2026-06-15` | `self.queryset=[e(2026-06-15)]` | `current_orga_events=[e]`, `past_orga_events=[]` | Đúng như kết quả mong đợi | Pass |
| V2-177-BB-06 | Cận biên | `event.date_to == today - 1 ngày` (`2026-06-14`) | `now().date() == 2026-06-15` | `self.queryset=[e(2026-06-14)]` | `current_orga_events=[]`, `past_orga_events=[e]` | Đúng như kết quả mong đợi | Pass |
| V2-177-BB-07 | Cận biên | `event.date_to == today + 1 ngày` (`2026-06-16`) | `now().date() == 2026-06-15` | `self.queryset=[e(2026-06-16)]` | `current_orga_events=[e]`, `past_orga_events=[]` | Đúng như kết quả mong đợi | Pass |
| V2-177-BB-08 | Biên | `len(self.queryset) == 0` (min=0) | `now().date() == 2026-06-15` | `self.queryset=[]` | `current_orga_events=[]`, `past_orga_events=[]` | Đúng như kết quả mong đợi | Pass |
| V2-177-BB-09 | Cận biên | `len(self.queryset) == 2` (min+2, 2 sự kiện current) | `now().date() == 2026-06-15` | `self.queryset=[e1(2026-06-15), e2(2026-06-16)]` | `current_orga_events=[e2, e1]`, `past_orga_events=[]` | Đúng như kết quả mong đợi | Pass |
