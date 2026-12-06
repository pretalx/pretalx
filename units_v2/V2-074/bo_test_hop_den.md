# Kiểm thử Hộp đen hợp nhất — V2-074 (`settings_snapshot`)

- **File nguồn:** `src/pretalx/common/log.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_074_settings_snapshot.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Forms / settings_keys | P1: không form → data = get_instance_data(); P2: có khóa | — |
| Path ∈ data (cột JSON) | P1: data[path] chứa name → lấy giá trị; P2: không chứa name → default() của field; P3: data[path] None → coi {} | — |
| Path ∉ data (cấu hình settings) | P1: giá trị thường; P2: LazyI18nString; P3: File | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-074-BB-01` | Phân hoạch | forms / settings_keys: P2; path ∈ data (cột JSON): P1; path ∉ data (hierarkey settings): P1 | event.display_settings={'heading_font':'Foo','text_font':''}; event.settings.mail_from='a@b.org'; FormA.Meta.json_fields={'heading_font':'display_settings'}, FormA.Meta.hierarkey_fields=('mail_from',) | settings_snapshot(event, FormA) | data['display_settings.heading_font']=='Foo'; data['display_settings'] không còn khóa 'heading_font' nhưng còn 'text_font'; data['settings.mail_from']=='a@b.org' | Đúng như kết quả mong đợi | **Pass** |
| `V2-074-BB-02` | Phân hoạch | forms / settings_keys: P2; path ∈ data (cột JSON): P2; path ∉ data (hierarkey settings): P2 | event.display_settings={} ; default() của field display_settings chứa heading_font=''; event.locales=['en']; settings.footer_text=LazyI18nString({'en':'Hi','de':'Hallo'}); FormA json {'heading_font':'display_settings'} + hierarkey ('footer_text',) | settings_snapshot(event, FormA) | data['display_settings.heading_font'] == giá trị mặc định (''); data['settings.footer_text']=={'en':'Hi'} (chỉ locale của event) | Đúng như kết quả mong đợi | **Pass** |
| `V2-074-BB-03` | Phân hoạch | forms / settings_keys: P2; path ∈ data (cột JSON): P3; path ∉ data (hierarkey settings): P3 | get_instance_data()['display_settings']=None; settings.some_file là File tên 'x/y.pdf'; FormA json {'heading_font':'display_settings'} + hierarkey ('some_file',) | settings_snapshot(event, FormA) | data['display_settings.heading_font'] lấy từ default(); data['display_settings']=={}; data['settings.some_file']=='x/y.pdf' | Đúng như kết quả mong đợi | **Pass** |
| `V2-074-BB-04` | Phân hoạch | forms / settings_keys: P1 | event với get_instance_data()={'name':{...},'display_settings':{'heading_font':'Foo'}} | settings_snapshot(event) | Trả về đúng dict get_instance_data(), không thêm khóa | Đúng như kết quả mong đợi | **Pass** |
