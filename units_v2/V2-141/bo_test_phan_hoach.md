# U202 · `ProfileStep.set_data` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/flow/steps.py` (dòng 427–438)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U202_ProfileStep_set_data.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `self có request`, `request.method`, `POST avatar_action`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self có request | P1: có | P2: không có thuộc tính request | không có biên số – chỉ phân hoạch |
| request.method | P1: POST; P2: GET | - | không có biên số – chỉ phân hoạch |
| POST avatar_action | P1: 'upload'/'remove'/'select_N'; P2: 'keep'; P3: thiếu/rỗng | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U202-BB-01 | self có request: P1; request.method: P1; POST avatar_action: P1 | cfp_session có data['profile'] | POST avatar_action='remove', set_data({'name':'A'}) | cfp_session['data']['profile']['avatar_action']=='remove' và dữ liệu name được lưu | Đúng như kết quả mong đợi | Pass |
| U202-BB-02 | self có request: P1; request.method: P1; POST avatar_action: P2 | như trên | POST avatar_action='keep', set_data({'name':'A'}) | Không lưu khóa avatar_action; name được lưu | Đúng như kết quả mong đợi | Pass |
| U202-BB-03 | self có request: P1; request.method: P1; POST avatar_action: P3 | như trên | POST không có avatar_action, set_data({'name':'A'}) | Không lưu khóa avatar_action | Đúng như kết quả mong đợi | Pass |
| U202-BB-04 | self có request: P1; request.method: P2 | request GET | set_data({'name':'A'}) | Chỉ gọi super().set_data, không có avatar_action | Đúng như kết quả mong đợi | Pass |
| U202-BB-05 | self có request: P2 | step chưa gán request | set_data({'name':'A'}) | Không ném AttributeError; chỉ lưu data [NGHI LỖI: BaseCfPStep.__init__ gán request=None nên hasattr(self, 'request') luôn True; self.request.method ném AttributeError khi step chưa gán request] | XFAIL (NGHI LỖI: BaseCfPStep.__init__ gán request=None nên hasattr(self, 'request') luôn True; self.request.method ném AttributeError khi step chưa gán request) | XFAIL |
