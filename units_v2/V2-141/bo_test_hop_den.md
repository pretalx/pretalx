# Bộ kiểm thử Hộp đen hợp nhất — V2-141 (`ProfileStep.set_data`)

- **File nguồn:** `src/pretalx/cfp/flow/steps.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_141_ProfileStep_set_data.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self có request`, `request.method`, `POST avatar_action`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self có request` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có | P2: không có thuộc tính request | không có biên số – chỉ phân hoạch |
| `request.method` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: POST; P2: GET | - | không có biên số – chỉ phân hoạch |
| `POST avatar_action` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: 'upload'/'remove'/'select_N'; P2: 'keep'; P3: thiếu/rỗng | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U202-BB-01` | Phân hoạch | self có request: P1; request.method: P1; POST avatar_action: P1 | cfp_session có data['profile'] | POST avatar_action='remove', set_data({'name':'A'}) | cfp_session['data']['profile']['avatar_action']=='remove' và dữ liệu name được lưu | Đúng như kết quả mong đợi | **Pass** |
| `U202-BB-02` | Phân hoạch | self có request: P1; request.method: P1; POST avatar_action: P2 | như trên | POST avatar_action='keep', set_data({'name':'A'}) | Không lưu khóa avatar_action; name được lưu | Đúng như kết quả mong đợi | **Pass** |
| `U202-BB-03` | Phân hoạch | self có request: P1; request.method: P1; POST avatar_action: P3 | như trên | POST không có avatar_action, set_data({'name':'A'}) | Không lưu khóa avatar_action | Đúng như kết quả mong đợi | **Pass** |
| `U202-BB-04` | Phân hoạch | self có request: P1; request.method: P2 | request GET | set_data({'name':'A'}) | Chỉ gọi super().set_data, không có avatar_action | Đúng như kết quả mong đợi | **Pass** |
| `U202-BB-05` | Phân hoạch | self có request: P2 | step chưa gán request | set_data({'name':'A'}) | Không ném AttributeError; chỉ lưu data [NGHI LỖI: BaseCfPStep.__init__ gán request=None nên hasattr(self, 'request') luôn True; self.request.method ném AttributeError khi step chưa gán request] | XFAIL (NGHI LỖI: BaseCfPStep.__init__ gán request=None nên hasattr(self, 'request') luôn True; self.request.method ném AttributeError khi step chưa gán request) | **XFAIL** |
