# Bộ kiểm thử Hộp đen hợp nhất — V2-074 (`settings_snapshot`)

- **File nguồn:** `src/pretalx/common/log.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_074_settings_snapshot.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `forms / settings_keys`, `path ∈ data (cột JSON)`, `path ∉ data (hierarkey settings)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `forms / settings_keys` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: không form → data = get_instance_data(); P2: có khóa | - | không có biên số – chỉ phân hoạch |
| `path ∈ data (cột JSON)` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: data[path] chứa name → lấy giá trị; P2: không chứa name → default() của field; P3: data[path] None → coi {} | - | không có biên số – chỉ phân hoạch |
| `path ∉ data (hierarkey settings)` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: giá trị thường; P2: LazyI18nString; P3: File | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U116-BB-01` | Phân hoạch | forms / settings_keys: P2; path ∈ data (cột JSON): P1; path ∉ data (hierarkey settings): P1 | event.display_settings={'heading_font':'Foo','text_font':''}; event.settings.mail_from='a@b.org'; FormA.Meta.json_fields={'heading_font':'display_settings'}, FormA.Meta.hierarkey_fields=('mail_from',) | settings_snapshot(event, FormA) | data['display_settings.heading_font']=='Foo'; data['display_settings'] không còn khóa 'heading_font' nhưng còn 'text_font'; data['settings.mail_from']=='a@b.org' | Đúng như kết quả mong đợi | **Pass** |
| `U116-BB-02` | Phân hoạch | forms / settings_keys: P2; path ∈ data (cột JSON): P2; path ∉ data (hierarkey settings): P2 | event.display_settings={} ; default() của field display_settings chứa heading_font=''; event.locales=['en']; settings.footer_text=LazyI18nString({'en':'Hi','de':'Hallo'}); FormA json {'heading_font':'display_settings'} + hierarkey ('footer_text',) | settings_snapshot(event, FormA) | data['display_settings.heading_font'] == giá trị mặc định (''); data['settings.footer_text']=={'en':'Hi'} (chỉ locale của event) | Đúng như kết quả mong đợi | **Pass** |
| `U116-BB-03` | Phân hoạch | forms / settings_keys: P2; path ∈ data (cột JSON): P3; path ∉ data (hierarkey settings): P3 | get_instance_data()['display_settings']=None; settings.some_file là File tên 'x/y.pdf'; FormA json {'heading_font':'display_settings'} + hierarkey ('some_file',) | settings_snapshot(event, FormA) | data['display_settings.heading_font'] lấy từ default(); data['display_settings']=={}; data['settings.some_file']=='x/y.pdf' | Đúng như kết quả mong đợi | **Pass** |
| `U116-BB-04` | Phân hoạch | forms / settings_keys: P1 | event với get_instance_data()={'name':{...},'display_settings':{'heading_font':'Foo'}} | settings_snapshot(event) | Trả về đúng dict get_instance_data(), không thêm khóa | Đúng như kết quả mong đợi | **Pass** |
