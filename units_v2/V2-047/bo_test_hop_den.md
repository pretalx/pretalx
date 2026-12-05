# Bộ kiểm thử Hộp đen hợp nhất — V2-047 (`EventAuth.post`)

- **File nguồn:** `src/pretalx/cfp/views/auth.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_047_EventAuth_post.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `request.POST["session"] & dữ liệu SessionStore`, `request.POST["target"]`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `request.POST["session"] & dữ liệu SessionStore` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: session hợp lệ, parent hợp lệ và chứa child_session_<pk> | P2: store.load() ném SuspiciousOperation/KeyError; P3: sparent.load() ném SuspiciousOperation/KeyError; P4: parentdata thiếu child_session_<pk> → PermissionDenied | không có biên số – chỉ phân hoạch |
| `request.POST["target"]` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: thiếu / rỗng → urls.base; P2: "cfp" → cfp.urls.public; P3: "schedule" → urls.schedule; P4: "wip_schedule" → wip_schedule.urls.public; P5: giá trị khác → urls.base | — | không có biên (Enum-like) |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-047-BB-01` | Phân hoạch | session: P1; target: P1 | Session và parent session hợp lệ | POST={"session": "s_ok"} (không có target) | Ghi request.session[key] = "p_ok", redirect tới urls.base (302) | Đúng như kết quả mong đợi | **Pass** |
| `V2-047-BB-02` | Phân hoạch | session: P1; target: P2 | Session và parent session hợp lệ | POST={"session": "s_ok", "target": "cfp"} | Redirect tới cfp.urls.public (302) | Đúng như kết quả mong đợi | **Pass** |
| `V2-047-BB-03` | Phân hoạch | session: P1; target: P3 | Session và parent session hợp lệ | POST={"session": "s_ok", "target": "schedule"} | Redirect tới urls.schedule (302) | Đúng như kết quả mong đợi | **Pass** |
| `V2-047-BB-04` | Phân hoạch | session: P1; target: P4 | Session và parent session hợp lệ | POST={"session": "s_ok", "target": "wip_schedule"} | Redirect tới wip_schedule.urls.public (302) | Đúng như kết quả mong đợi | **Pass** |
| `V2-047-BB-05` | Phân hoạch | session: P1; target: P5 | Session và parent session hợp lệ | POST={"session": "s_ok", "target": "other"} | Redirect tới urls.base (302) | Đúng như kết quả mong đợi | **Pass** |
| `V2-047-BB-06` | Phân hoạch | session: P2 | store.load() ném SuspiciousOperation | POST={"session": "s_bad"} | Ném PermissionDenied | Đúng như kết quả mong đợi | **Pass** |
| `V2-047-BB-07` | Phân hoạch | session: P3 | sparent.load() ném KeyError | POST={"session": "s_bad_parent"} | Ném PermissionDenied | Đúng như kết quả mong đợi | **Pass** |
| `V2-047-BB-08` | Phân hoạch | session: P4 | parentdata thiếu child_session_<pk> | POST={"session": "s_no_child"} | Ném PermissionDenied | Đúng như kết quả mong đợi | **Pass** |
