# Kiểm thử Hộp đen hợp nhất — V2-141 (`ProfileStep.set_data`)

- **File nguồn:** `src/pretalx/cfp/flow/steps.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_141_ProfileStep_set_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self có request | P1: có | P2: không có thuộc tính request |
| Request.method | P1: POST; P2: GET | — |
| POST avatar_action | P1: 'upload'/'remove'/'select_N'; P2: 'keep'; P3: thiếu/rỗng | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-141-BB-01` | Phân hoạch | self có request: P1; request.method: P1; POST avatar_action: P1 | cfp_session có data['profile'] | POST avatar_action='remove', set_data({'name':'A'}) | cfp_session['data']['profile']['avatar_action']=='remove' và dữ liệu name được lưu | Đúng như kết quả mong đợi | **Pass** |
| `V2-141-BB-02` | Phân hoạch | self có request: P1; request.method: P1; POST avatar_action: P2 | như trên | POST avatar_action='keep', set_data({'name':'A'}) | Không lưu khóa avatar_action; name được lưu | Đúng như kết quả mong đợi | **Pass** |
| `V2-141-BB-03` | Phân hoạch | self có request: P1; request.method: P1; POST avatar_action: P3 | như trên | POST không có avatar_action, set_data({'name':'A'}) | Không lưu khóa avatar_action | Đúng như kết quả mong đợi | **Pass** |
| `V2-141-BB-04` | Phân hoạch | self có request: P1; request.method: P2 | request GET | set_data({'name':'A'}) | Chỉ gọi super().set_data, không có avatar_action | Đúng như kết quả mong đợi | **Pass** |
| `V2-141-BB-05` | Phân hoạch | self có request: P2 | step chưa gán request | set_data({'name':'A'}) | Không ném AttributeError; chỉ lưu data [NGHI LỖI: BaseCfPStep.__init__ gán request=None nên hasattr(self, 'request') luôn True; self.request.method ném AttributeError khi step chưa gán request] | Fail (NGHI LỖI: BaseCfPStep.__init__ gán request=None nên hasattr(self, 'request') luôn True; self.request.method ném AttributeError khi step chưa gán request) | **Fail** |
