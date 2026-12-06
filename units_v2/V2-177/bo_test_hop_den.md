# Kiểm thử Hộp đen hợp nhất — V2-177 (`DashboardEventListView.get_context_data`)

- **File nguồn:** `src/pretalx/orga/views/dashboard.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_177_DashboardEventListView_get_context_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Ngày kết thúc sự kiện (event.date_to) | Ngày (bước nhảy 1 ngày) | 2026-06-20 | 2026-06-14 (hôm qua, today - 1), 2026-06-15 (hôm nay, today), 2026-06-16 (ngày mai, today + 1) |
| Số sự kiện trong self.queryset | Số lượng phần tử (bước nhảy 1) | 2 sự kiện | 0 sự kiện (rỗng, không thể < 0), 1 sự kiện, 2 sự kiện |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Người dùng đang đăng nhập (`self.request.user`), Tham số bổ sung (`**kwargs`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách sự kiện quản lý (self.queryset) | P1: danh sách rỗng [] → current_orga_events và past_orga_events đều rỗng; P2: danh sách có ít nhất 1 sự kiện → phân loại từng sự kiện theo date_to | Không có |
| Ngày kết thúc sự kiện (event.date_to) | P1: lớn hơn hoặc bằng ngày hiện tại (date_to >= today) → chèn vào đầu current_orga_events; P2: nhỏ hơn ngày hiện tại (date_to < today) → thêm vào cuối past_orga_events | Không có |
| Người dùng đang đăng nhập (self.request.user) | P1: đối tượng người dùng hợp lệ → truyền vào speaker_events_for_user để gán speaker_events | Không có |
| Tham số bổ sung (**kwargs) | P1: không có hoặc có cặp khóa bổ sung (vd extra='x') → chuyển tiếp sang super().get_context_data | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-177-BB-01` | Phân hoạch yếu | queryset: P1 (rỗng); user: P1; kwargs: P1 | today=2026-06-15; speaker_events_for_user trả về ["spk1"] | self.queryset=[], extra="x" | current_orga_events=[], past_orga_events=[], speaker_events=["spk1"], extra="x" | Đúng như kết quả mong đợi | **Pass** |
| `V2-177-BB-02` | Phân hoạch yếu | queryset: P2; event.date_to: P1 (chỉ current) | today=2026-06-15 | self.queryset=[e1(2026-06-20), e2(2026-07-01)] | current_orga_events=[e2, e1] (đảo ngược do insert(0, ...)), past_orga_events=[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-177-BB-03` | Phân hoạch yếu | queryset: P2; event.date_to: P2 (chỉ past) | today=2026-06-15 | self.queryset=[p1(2026-05-01), p2(2026-06-01)] | current_orga_events=[], past_orga_events=[p1, p2] (giữ thứ tự) | Đúng như kết quả mong đợi | **Pass** |
| `V2-177-BB-04` | Phân hoạch yếu | queryset: P2; event.date_to: P1 + P2 (hỗn hợp) | today=2026-06-15 | self.queryset=[c1(2026-06-15), p1(2026-06-10), c2(2026-06-20)] | current_orga_events=[c2, c1], past_orga_events=[p1] | Đúng như kết quả mong đợi | **Pass** |
| `V2-177-BB-05` | Biên | event.date_to == today (2026-06-15) | now().date() == 2026-06-15 | self.queryset=[e(2026-06-15)] | current_orga_events=[e], past_orga_events=[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-177-BB-06` | Cận biên | event.date_to == today - 1 ngày (2026-06-14) | now().date() == 2026-06-15 | self.queryset=[e(2026-06-14)] | current_orga_events=[], past_orga_events=[e] | Đúng như kết quả mong đợi | **Pass** |
| `V2-177-BB-07` | Cận biên | event.date_to == today + 1 ngày (2026-06-16) | now().date() == 2026-06-15 | self.queryset=[e(2026-06-16)] | current_orga_events=[e], past_orga_events=[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-177-BB-08` | Biên | len(self.queryset) == 0 (min=0) | now().date() == 2026-06-15 | self.queryset=[] | current_orga_events=[], past_orga_events=[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-177-BB-09` | Cận biên | len(self.queryset) == 2 (2 sự kiện current) | now().date() == 2026-06-15 | self.queryset=[e1(2026-06-15), e2(2026-06-16)] | current_orga_events=[e2, e1], past_orga_events=[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-177-BB-10` | Cận biên | len(self.queryset) == 1 (min+1, 1 sự kiện tại nom) | now().date() == 2026-06-15 | self.queryset=[e1(2026-06-20)] | current_orga_events=[e1], past_orga_events=[] | Đúng như kết quả mong đợi | **Pass** |
