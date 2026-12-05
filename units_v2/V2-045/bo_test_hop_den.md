# Bộ kiểm thử Hộp đen hợp nhất — V2-045 (`CfPFlow.update_field_config`)

- **File nguồn:** `src/pretalx/cfp/flow/flow.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_045_CfPFlow_update_field_config.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `step_id trong config`, `field_key trong fields`, `label`, `help_text`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `step_id trong config` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đã có; P2: chưa có (tạo mới) | - | không có biên số – chỉ phân hoạch |
| `field_key trong fields` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: đã có; P2: chưa có (append) | - | không có biên số – chỉ phân hoạch |
| `label` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: chuỗi khác rỗng; P2: None/'' | - | không có biên số – chỉ phân hoạch |
| `help_text` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: chuỗi khác rỗng; P2: None/'' | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U129-BB-01` | Phân hoạch | step_id trong config: P2; field_key trong fields: P2; label: P1; help_text: P1 | flow có config {'steps':{}} (chưa có step 'info') | update_field_config('info','title',label='T',help_text='H') | cfp.settings['flow'] lưu steps.info.fields gồm 1 field key='title', label và help_text lưu dạng chuỗi đa ngôn ngữ (bản tiếng Anh 'T' và 'H'); cfp.save() được gọi | Đúng như kết quả mong đợi | **Pass** |
| `U129-BB-02` | Phân hoạch | step_id trong config: P1; field_key trong fields: P1; label: P2; help_text: P2 | config info.fields=[{'key':'title','label':'Old','help_text':'OldH'}] | update_field_config('info','title',label='', help_text=None) | field title giữ nguyên label 'Old', help_text 'OldH' (lưu dạng chuỗi đa ngôn ngữ, bản tiếng Anh); chuỗi rỗng/None không ghi đè | Đúng như kết quả mong đợi | **Pass** |
| `U129-BB-03` | Phân hoạch | step_id trong config: P2; field_key trong fields: P2; label: P1; help_text: P2 | self.config == {} (flow chưa từng cấu hình) | update_field_config('profile','name',label='N') | DB lưu steps.profile.fields==[{'key':'name','label':'N'}]; mong đợi self.config cũng phản ánh thay đổi [NGHI LỖI: config.copy() là shallow copy – khi self.config chưa có khóa 'steps' thì step mới chỉ thêm vào bản copy nên self.config không được cập nhật, còn khi đã có 'steps' thì self.config bị sửa tại chỗ (không nhất quán)] | XFAIL (NGHI LỖI: config.copy() là shallow copy nên self.config không được cập nhật khi chưa có khóa 'steps') | **XFAIL** |
