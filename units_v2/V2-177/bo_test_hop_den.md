# Bộ kiểm thử Hộp đen hợp nhất — V2-177 (`DashboardEventListView.get_context_data`)

- **File nguồn:** `src/pretalx/orga/views/dashboard.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_177_DashboardEventListView_get_context_data.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - ``self.queryset` (phân loại theo `event.date_to` so với `now().date()`)` — Kiểu/bước: `date (YYYY-MM-DD) (ε = 1 ngày)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `event.date_to`: `today - 1 ngày`, `today`, `today + 1 ngày`; số phần tử `queryset`: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.request.user`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| ``self.queryset` (phân loại theo `event.date_to` so với `now().date()`)` | date (YYYY-MM-DD) (ε = 1 ngày) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | `event.date_to`: `today - 1 ngày`, `today`, `today + 1 ngày`; số phần tử `queryset`: 0, 1, 2 |
| `self.request.user` | int / miền có thứ tự | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-177-BB-01` | Phân hoạch yếu | queryset: P1 (rỗng) | today=2026-06-15; speaker_events_for_user trả về ["spk1"] | self.queryset=[], extra="x" | current_orga_events=[], past_orga_events=[], speaker_events=["spk1"], extra="x" | Đúng như kết quả mong đợi | **Pass** |
| `V2-177-BB-02` | Phân hoạch yếu | queryset: P2 (chỉ current) | today=2026-06-15 | self.queryset=[e1(2026-06-20), e2(2026-07-01)] | current_orga_events=[e2, e1] (đảo ngược do insert(0, ...)), past_orga_events=[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-177-BB-03` | Phân hoạch yếu | queryset: P3 (chỉ past) | today=2026-06-15 | self.queryset=[p1(2026-05-01), p2(2026-06-01)] | current_orga_events=[], past_orga_events=[p1, p2] (giữ thứ tự) | Đúng như kết quả mong đợi | **Pass** |
| `V2-177-BB-04` | Phân hoạch yếu | queryset: P4 (hỗn hợp) | today=2026-06-15 | self.queryset=[c1(2026-06-15), p1(2026-06-10), c2(2026-06-20)] | current_orga_events=[c2, c1], past_orga_events=[p1] | Đúng như kết quả mong đợi | **Pass** |
| `V2-177-BB-05` | Biên | event.date_to == today (2026-06-15) | now().date() == 2026-06-15 | self.queryset=[e(2026-06-15)] | current_orga_events=[e], past_orga_events=[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-177-BB-06` | Cận biên | event.date_to == today - 1 ngày (2026-06-14) | now().date() == 2026-06-15 | self.queryset=[e(2026-06-14)] | current_orga_events=[], past_orga_events=[e] | Đúng như kết quả mong đợi | **Pass** |
| `V2-177-BB-07` | Cận biên | event.date_to == today + 1 ngày (2026-06-16) | now().date() == 2026-06-15 | self.queryset=[e(2026-06-16)] | current_orga_events=[e], past_orga_events=[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-177-BB-08` | Biên | len(self.queryset) == 0 (min=0) | now().date() == 2026-06-15 | self.queryset=[] | current_orga_events=[], past_orga_events=[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-177-BB-09` | Cận biên | len(self.queryset) == 2 (min+2, 2 sự kiện current) | now().date() == 2026-06-15 | self.queryset=[e1(2026-06-15), e2(2026-06-16)] | current_orga_events=[e2, e1], past_orga_events=[] | Đúng như kết quả mong đợi | **Pass** |
