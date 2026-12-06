# Kiểm thử Hộp đen hợp nhất — V2-047 (`EventAuth.post`)

- **File nguồn:** `src/pretalx/cfp/views/auth.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_047_EventAuth_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Không có biến mang biên số | — | — | Chỉ áp dụng phân hoạch ở Mục 2 |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Khóa phiên từ biểu mẫu (request.POST["session"]) | P1: Khóa phiên hợp lệ tải được dữ liệu chứa khóa truy cập sự kiện | P2: Khóa phiên lỗi hoặc hỏng dữ liệu (store.load() ném SuspiciousOperation hoặc KeyError) → PermissionDenied |
| Dữ liệu phiên cha (parentdata trong SessionStore) | P1: Tải thành công và có khóa child_session_<pk> | P2: Tải thất bại (sparent.load() ném SuspiciousOperation hoặc KeyError) → PermissionDenied; P3: Thiếu khóa child_session_<pk> → PermissionDenied |
| Đích chuyển hướng (request.POST["target"]) | P1: Thiếu hoặc rỗng → urls.base; P2: "cfp" → cfp.urls.public; P3: "schedule" → urls.schedule; P4: "wip_schedule" → wip_schedule.urls.public; P5: Giá trị chuỗi khác → urls.base | — |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-047-BB-01` | Phân hoạch | session: P1; parentdata: P1; target: P1 | Phiên con và phiên cha hợp lệ | POST={"session": "s_ok"} (không có target) | Ghi request.session[key] = "p_ok", redirect tới urls.base (302) | Đúng như kết quả mong đợi | **Pass** |
| `V2-047-BB-02` | Phân hoạch | session: P1; parentdata: P1; target: P2 | Phiên con và phiên cha hợp lệ | POST={"session": "s_ok", "target": "cfp"} | Redirect tới cfp.urls.public (302) | Đúng như kết quả mong đợi | **Pass** |
| `V2-047-BB-03` | Phân hoạch | session: P1; parentdata: P1; target: P3 | Phiên con và phiên cha hợp lệ | POST={"session": "s_ok", "target": "schedule"} | Redirect tới urls.schedule (302) | Đúng như kết quả mong đợi | **Pass** |
| `V2-047-BB-04` | Phân hoạch | session: P1; parentdata: P1; target: P4 | Phiên con và phiên cha hợp lệ | POST={"session": "s_ok", "target": "wip_schedule"} | Redirect tới wip_schedule.urls.public (302) | Đúng như kết quả mong đợi | **Pass** |
| `V2-047-BB-05` | Phân hoạch | session: P1; parentdata: P1; target: P5 | Phiên con và phiên cha hợp lệ | POST={"session": "s_ok", "target": "other"} | Redirect tới urls.base (302) | Đúng như kết quả mong đợi | **Pass** |
| `V2-047-BB-06` | Phân hoạch | session: P2 | store.load() ném SuspiciousOperation | POST={"session": "s_bad"} | Ném PermissionDenied | Đúng như kết quả mong đợi | **Pass** |
| `V2-047-BB-07` | Phân hoạch | session: P1; parentdata: P2 | sparent.load() ném KeyError | POST={"session": "s_bad_parent"} | Ném PermissionDenied | Đúng như kết quả mong đợi | **Pass** |
| `V2-047-BB-08` | Phân hoạch | session: P1; parentdata: P3 | parentdata thiếu child_session_<pk> | POST={"session": "s_no_child"} | Ném PermissionDenied | Đúng như kết quả mong đợi | **Pass** |
