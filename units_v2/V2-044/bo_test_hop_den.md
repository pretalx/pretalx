# Bộ kiểm thử Hộp đen hợp nhất — V2-044 (`CfPFlow.get_config`)

- **File nguồn:** `src/pretalx/cfp/flow/flow.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_044_CfPFlow_get_config.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `data` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài `str` (0 vs `"{}"`), số phần tử trong `data["steps"]` (0, 1, 2).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `json_compat`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `data` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: str JSON hợp lệ biểu diễn dict có steps là dict; P2: dict có steps là dict; P3: dict có steps không phải dict hoặc thiếu steps; P4: chuỗi rỗng "" hoặc giá trị không phải dict (None, list, JSON "[1,2]") → trả về {} | P5: str không rỗng sai cú pháp JSON → JSONDecodeError | độ dài `str` (0 vs `"{}"`), số phần tử trong `data["steps"]` (0, 1, 2) |
| `json_compat` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: False (giữ nguyên dict); P2: True (chuyển qua json_roundtrip) | — | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-044-BB-01` | Phân hoạch | data: P1; json_compat: P1 | self._get_step_config_from_data trả về {"parsed": v} | data='{"steps": {"info": {"title": "A"}}}', json_compat=False | Trả về {"steps": {"info": {"parsed": {"title": "A"}}}} | Đúng như kết quả mong đợi | **Pass** |
| `V2-044-BB-02` | Phân hoạch | data: P2; json_compat: P2 | self._get_step_config_from_data trả về {"k": 1} | data={"steps": {"s1": 1}}, json_compat=True | Trả về {"steps": {"s1": {"k": 1}}} đã qua json_roundtrip | Đúng như kết quả mong đợi | **Pass** |
| `V2-044-BB-03` | Phân hoạch | data: P3; json_compat: P1 | self hợp lệ | data={"steps": ["invalid"]}, json_compat=False | Trả về {"steps": {}} | Đúng như kết quả mong đợi | **Pass** |
| `V2-044-BB-04` | Phân hoạch | data: P4 (không phải dict); json_compat: P1 | self hợp lệ | data=None, json_compat=False | Trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-044-BB-05` | Phân hoạch | data: P4 (JSON list); json_compat: P1 | self hợp lệ | data='[1, 2]', json_compat=False | Trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-044-BB-06` | Phân hoạch | data: P5 (JSON lỗi); json_compat: P1 | self hợp lệ | data='{invalid', json_compat=False | Ném json.JSONDecodeError | Đúng như kết quả mong đợi | **Pass** |
| `V2-044-BB-07` | Biên | data chuỗi độ dài 0 ("") | self hợp lệ | data="", json_compat=False | Trả về {} (không gọi json.loads) | Đúng như kết quả mong đợi | **Pass** |
| `V2-044-BB-08` | Cận biên | data chuỗi JSON dict rỗng "{}" (độ dài 2, 0 key) | self hợp lệ | data="{}", json_compat=False | Trả về {"steps": {}} | Đúng như kết quả mong đợi | **Pass** |
| `V2-044-BB-09` | Biên | data["steps"] có 0 phần tử ({}) | self hợp lệ | data={"steps": {}}, json_compat=False | Trả về {"steps": {}} (vòng lặp 0 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-044-BB-10` | Cận biên | data["steps"] có 1 phần tử | self._get_step_config_from_data trả về v | data={"steps": {"s1": 1}}, json_compat=False | Trả về {"steps": {"s1": 1}} (vòng lặp 1 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-044-BB-11` | Cận biên | data["steps"] có 2 phần tử | self._get_step_config_from_data trả về v | data={"steps": {"s1": 1, "s2": 2}}, json_compat=False | Trả về {"steps": {"s1": 1, "s2": 2}} (vòng lặp 2 lần) | Đúng như kết quả mong đợi | **Pass** |
