# U129 · `CfPFlow.update_field_config` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/flow/flow.py` (dòng 149–168)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U129_CfPFlow_update_field_config.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `step_id trong config`, `field_key trong fields`, `label`, `help_text`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| step_id trong config | P1: đã có; P2: chưa có (tạo mới) | - | không có biên số – chỉ phân hoạch |
| field_key trong fields | P1: đã có; P2: chưa có (append) | - | không có biên số – chỉ phân hoạch |
| label | P1: chuỗi khác rỗng; P2: None/'' | - | không có biên số – chỉ phân hoạch |
| help_text | P1: chuỗi khác rỗng; P2: None/'' | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U129-BB-01 | step_id trong config: P2; field_key trong fields: P2; label: P1; help_text: P1 | flow có config {'steps':{}} (chưa có step 'info') | update_field_config('info','title',label='T',help_text='H') | cfp.settings['flow'] lưu steps.info.fields gồm 1 field key='title', label và help_text lưu dạng chuỗi đa ngôn ngữ (bản tiếng Anh 'T' và 'H'); cfp.save() được gọi | Đúng như kết quả mong đợi | Pass |
| U129-BB-02 | step_id trong config: P1; field_key trong fields: P1; label: P2; help_text: P2 | config info.fields=[{'key':'title','label':'Old','help_text':'OldH'}] | update_field_config('info','title',label='', help_text=None) | field title giữ nguyên label 'Old', help_text 'OldH' (lưu dạng chuỗi đa ngôn ngữ, bản tiếng Anh); chuỗi rỗng/None không ghi đè | Đúng như kết quả mong đợi | Pass |
| U129-BB-03 | step_id trong config: P2; field_key trong fields: P2; label: P1; help_text: P2 | self.config == {} (flow chưa từng cấu hình) | update_field_config('profile','name',label='N') | DB lưu steps.profile.fields==[{'key':'name','label':'N'}]; mong đợi self.config cũng phản ánh thay đổi [NGHI LỖI: config.copy() là shallow copy – khi self.config chưa có khóa 'steps' thì step mới chỉ thêm vào bản copy nên self.config không được cập nhật, còn khi đã có 'steps' thì self.config bị sửa tại chỗ (không nhất quán)] | XFAIL (NGHI LỖI: config.copy() là shallow copy nên self.config không được cập nhật khi chưa có khóa 'steps') | XFAIL |
