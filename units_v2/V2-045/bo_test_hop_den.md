# Kiểm thử Hộp đen hợp nhất — V2-045 (`CfPFlow.update_field_config`)

- **File nguồn:** `src/pretalx/cfp/flow/flow.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_045_CfPFlow_update_field_config.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Step_id trong config | P1: đã có; P2: chưa có (tạo mới) | — |
| Field_key trong fields | P1: đã có; P2: chưa có (append) | — |
| Label | P1: chuỗi khác rỗng; P2: None/'' | — |
| Help_text | P1: chuỗi khác rỗng; P2: None/'' | — |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-045-BB-01` | Phân hoạch | step_id trong config: P2; field_key trong fields: P2; label: P1; help_text: P1 | flow có config {'steps':{}} (chưa có step 'info') | update_field_config('info','title',label='T',help_text='H') | cfp.settings['flow'] lưu steps.info.fields gồm 1 field key='title', label và help_text lưu dạng chuỗi đa ngôn ngữ (bản tiếng Anh 'T' và 'H'); cfp.save() được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-045-BB-02` | Phân hoạch | step_id trong config: P1; field_key trong fields: P1; label: P2; help_text: P2 | config info.fields=[{'key':'title','label':'Old','help_text':'OldH'}] | update_field_config('info','title',label='', help_text=None) | field title giữ nguyên label 'Old', help_text 'OldH' (lưu dạng chuỗi đa ngôn ngữ, bản tiếng Anh); chuỗi rỗng/None không ghi đè | Đúng như kết quả mong đợi | **Pass** |
| `V2-045-BB-03` | Phân hoạch | step_id trong config: P2; field_key trong fields: P2; label: P1; help_text: P2 | self.config == {} (flow chưa từng cấu hình) | update_field_config('profile','name',label='N') | DB lưu steps.profile.fields==[{'key':'name','label':'N'}]; mong đợi self.config cũng phản ánh thay đổi [NGHI LỖI: config.copy() là shallow copy – khi self.config chưa có khóa 'steps' thì step mới chỉ thêm vào bản copy nên self.config không được cập nhật, còn khi đã có 'steps' thì self.config bị sửa tại chỗ (không nhất quán)] | Fail (NGHI LỖI: config.copy() là shallow copy nên self.config không được cập nhật khi chưa có khóa 'steps') | **Fail** |
