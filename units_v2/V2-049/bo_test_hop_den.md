# Kiểm thử Hộp đen hợp nhất — V2-049 (`AvailabilitiesField.clean`)

- **File nguồn:** `src/pretalx/common/forms/fields.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_049_AvailabilitiesField_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số khoảng thời gian rảnh (value dạng danh sách) | Số lượng phần tử (bước nhảy 1) | 2 khoảng | Mốc rỗng 0: 0, 1 (không thể < 0) |
| Độ dài chuỗi đầu vào (value dạng chuỗi) | Độ dài chuỗi (bước nhảy 1 ký tự) | 48 ký tự ('{"availabilities": [{"start": "s1", "end": "e1"}]}') | Mốc rỗng 0 ký tự: 0 (""), 1 ("a") (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Trường bắt buộc (self.required).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Giá trị đầu vào (value) | P1: Danh sách hợp lệ (tự bọc thành {"availabilities": value}); P2: Dict hợp lệ; P3: Chuỗi JSON hợp lệ; P4: Chuỗi rỗng "" hoặc None khi required=False → [] | P5: Danh sách rỗng khi required=True → ValidationError(code="required_availability"); P6: Dữ liệu sai định dạng làm _validate_availability hoặc JSON parse báo lỗi |
| Trường bắt buộc (self.required) | P1: Tắt (False); P2: Bật (True) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-049-BB-01` | Phân hoạch | value: P1; required: P2 | event.id=5, _parse và _validate hợp lệ | value=[{"start": "s1", "end": "e1"}] | Trả về [Availability(event_id=5, start="s1", end="e1")] | Đúng như kết quả mong đợi | **Pass** |
| `V2-049-BB-02` | Phân hoạch | value: P2; required: P1 | event.id=5 | value={"availabilities": [{"start": "s1", "end": "e1"}]} | Trả về [Availability(event_id=5, start="s1", end="e1")] | Đúng như kết quả mong đợi | **Pass** |
| `V2-049-BB-03` | Phân hoạch | value: P3; required: P1 | event.id=5 | value='{"availabilities": [{"start": "s1", "end": "e1"}]}' | Trả về [Availability(event_id=5, start="s1", end="e1")] | Đúng như kết quả mong đợi | **Pass** |
| `V2-049-BB-04` | Phân hoạch | value: P4; required: P1 | required=False | value="" | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-049-BB-05` | Phân hoạch | value: P5; required: P2 | required=True | value=[] | Ném ValidationError với code="required_availability" | Đúng như kết quả mong đợi | **Pass** |
| `V2-049-BB-06` | Phân hoạch | value: P6; required: P1 | _validate_availability ném ValidationError("bad") | value=[{"bad": 1}] | Ném ValidationError("bad") | Đúng như kết quả mong đợi | **Pass** |
| `V2-049-BB-07` | Biên | value dạng danh sách: 0 phần tử ([]), required=False | required=False | value=[] | Trả về [] (vòng lặp 0 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-049-BB-08` | Biên | value dạng danh sách: 0 phần tử ([]), required=True | required=True | value=[] | Ném ValidationError (code="required_availability") | Đúng như kết quả mong đợi | **Pass** |
| `V2-049-BB-09` | Cận biên | value dạng danh sách: 1 phần tử | required=True | value=[{"start": "s1", "end": "e1"}] | Trả về 1 Availability | Đúng như kết quả mong đợi | **Pass** |
| `V2-049-BB-10` | Cận biên | value dạng danh sách: 2 phần tử | required=True | value=[{"start": "s1", "end": "e1"}, {"start": "s2", "end": "e2"}] | Trả về 2 Availability | Đúng như kết quả mong đợi | **Pass** |
| `V2-049-BB-11` | Biên | độ dài chuỗi value: 0 ký tự (""), required=False | required=False | value="" | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-049-BB-12` | Cận biên | độ dài chuỗi value: 1 ký tự ("a"), required=False | required=False | value="a" | Chuỗi không rỗng đi qua _parse_availabilities_json → ném json.JSONDecodeError | Đúng như kết quả mong đợi | **Pass** |
