# Bộ kiểm thử Hộp đen hợp nhất — V2-165 (`OrgaCRUDView.get_reverse_kwargs`)

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_165_OrgaCRUDView_get_reverse_kwargs.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.event`, `self.organiser`, `*args, **kwargs`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.event` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: có đối tượng event (khác None, có .slug) → thêm result['event'] = self.event.slug; P2: None → kiểm tra self.organiser | không có | không có biên số – chỉ phân hoạch |
| `self.organiser` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: có đối tượng organiser (khác None, có .slug) → thêm result['organiser'] = self.organiser.slug khi self.event là None; P2: None → không thêm khóa | không có | không có biên số – chỉ phân hoạch |
| `*args, **kwargs` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: không truyền tham số phụ; P2: có tham số phụ truyền tiếp cho super().get_reverse_kwargs | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-165-BB-01` | Phân hoạch | self.event: P1; self.organiser: P2; *args, **kwargs: P1 | super().get_reverse_kwargs() trả về {'pk': 1} | self.event = SimpleNamespace(slug='conf2026'), self.organiser = None, get_reverse_kwargs() | {'pk': 1, 'event': 'conf2026'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-165-BB-02` | Phân hoạch | self.event: P1; self.organiser: P1; *args, **kwargs: P2 | super().get_reverse_kwargs(*args, **kwargs) trả về {'pk': 2} | self.event = SimpleNamespace(slug='conf2026'), self.organiser = SimpleNamespace(slug='org1'), get_reverse_kwargs('a', extra=1) | {'pk': 2, 'event': 'conf2026'} (không có 'organiser', chuyển tiếp ('a',) và {'extra': 1} cho super()) | Đúng như kết quả mong đợi | **Pass** |
| `V2-165-BB-03` | Phân hoạch | self.event: P2; self.organiser: P1; *args, **kwargs: P1 | super().get_reverse_kwargs() trả về {'pk': 3} | self.event = None, self.organiser = SimpleNamespace(slug='org1'), get_reverse_kwargs() | {'pk': 3, 'organiser': 'org1'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-165-BB-04` | Phân hoạch | self.event: P2; self.organiser: P2; *args, **kwargs: P1 | super().get_reverse_kwargs() trả về {'pk': 4} | self.event = None, self.organiser = None, get_reverse_kwargs() | {'pk': 4} (không có 'event' hay 'organiser') | Đúng như kết quả mong đợi | **Pass** |
