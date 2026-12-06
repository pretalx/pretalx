# Kiểm thử Hộp đen hợp nhất — V2-044 (`CfPFlow.get_config`)

- **File nguồn:** `src/pretalx/cfp/flow/flow.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_044_CfPFlow_get_config.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Độ dài chuỗi đầu vào (data dạng chuỗi) | Độ dài chuỗi (bước nhảy 1 ký tự) | 38 ký tự ('{"steps": {"info": {"title": "A"}}}') | Mốc rỗng 0 ký tự: 0 (""), 1 ("1"), 2 ("{}") (không thể < 0) |
| Số bước trong mục steps (data["steps"]) | Số lượng phần tử (bước nhảy 1) | 2 bước | Mốc rỗng 0: 0, 1 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Chế độ tương thích JSON (json_compat).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Dữ liệu cấu hình đầu vào (data) | P1: Chuỗi JSON hợp lệ biểu diễn dict có steps là dict; P2: Dict có steps là dict; P3: Dict có steps không phải dict hoặc thiếu steps; P4: Chuỗi rỗng "" hoặc giá trị không phải dict (None, list, JSON "[1,2]") → trả về {} | P5: Chuỗi không rỗng sai cú pháp JSON → ném JSONDecodeError |
| Chế độ tương thích JSON (json_compat) | P1: Tắt (False) → giữ nguyên dict; P2: Bật (True) → chuyển qua json_roundtrip | — |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-044-BB-01` | Phân hoạch | data: P1; json_compat: P1 | self._get_step_config_from_data trả về {"parsed": v} | data='{"steps": {"info": {"title": "A"}}}', json_compat=False | Trả về {"steps": {"info": {"parsed": {"title": "A"}}}} | Đúng như kết quả mong đợi | **Pass** |
| `V2-044-BB-02` | Phân hoạch | data: P2; json_compat: P2 | self._get_step_config_from_data trả về {"k": 1} | data={"steps": {"s1": 1}}, json_compat=True | Trả về {"steps": {"s1": {"k": 1}}} đã qua json_roundtrip | Đúng như kết quả mong đợi | **Pass** |
| `V2-044-BB-03` | Phân hoạch | data: P3; json_compat: P1 | self hợp lệ | data={"steps": ["invalid"]}, json_compat=False | Trả về {"steps": {}} | Đúng như kết quả mong đợi | **Pass** |
| `V2-044-BB-04` | Phân hoạch | data: P4 (None); json_compat: P1 | self hợp lệ | data=None, json_compat=False | Trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-044-BB-05` | Phân hoạch | data: P4 (JSON list); json_compat: P1 | self hợp lệ | data='[1, 2]', json_compat=False | Trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-044-BB-06` | Phân hoạch | data: P5 (JSON lỗi); json_compat: P1 | self hợp lệ | data='{invalid', json_compat=False | Ném json.JSONDecodeError | Đúng như kết quả mong đợi | **Pass** |
| `V2-044-BB-07` | Biên | độ dài chuỗi data: 0 ký tự ("") | self hợp lệ | data="", json_compat=False | Trả về {} (không gọi json.loads) | Đúng như kết quả mong đợi | **Pass** |
| `V2-044-BB-08` | Cận biên | độ dài chuỗi data: 2 ký tự ("{}", dict rỗng) | self hợp lệ | data="{}", json_compat=False | Trả về {"steps": {}} | Đúng như kết quả mong đợi | **Pass** |
| `V2-044-BB-09` | Biên | data["steps"]: 0 bước ({}) | self hợp lệ | data={"steps": {}}, json_compat=False | Trả về {"steps": {}} (vòng lặp 0 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-044-BB-10` | Cận biên | data["steps"]: 1 bước | self._get_step_config_from_data trả về v | data={"steps": {"s1": 1}}, json_compat=False | Trả về {"steps": {"s1": 1}} (vòng lặp 1 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-044-BB-11` | Cận biên | data["steps"]: 2 bước | self._get_step_config_from_data trả về v | data={"steps": {"s1": 1, "s2": 2}}, json_compat=False | Trả về {"steps": {"s1": 1, "s2": 2}} (vòng lặp 2 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-044-BB-12` | Cận biên | độ dài chuỗi data: cận biên trên 1 ký tự ("1") | self hợp lệ | data="1", json_compat=False | Parse thành số nguyên 1 (không phải dict) → trả về {} | Đúng như kết quả mong đợi | **Pass** |
