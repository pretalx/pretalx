# U116 · `settings_snapshot` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/log.py` (dòng 152–174)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U116_settings_snapshot.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| forms / settings_keys | P1: không form → data = get_instance_data(); P2: có khóa | - | không có biên số – chỉ phân hoạch |
| path ∈ data (cột JSON) | P1: data[path] chứa name → lấy giá trị; P2: không chứa name → default() của field; P3: data[path] None → coi {} | - | không có biên số – chỉ phân hoạch |
| path ∉ data (hierarkey settings) | P1: giá trị thường; P2: LazyI18nString; P3: File | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U116-BB-01 | forms / settings_keys: P2; path ∈ data (cột JSON): P1; path ∉ data (hierarkey settings): P1 | event.display_settings={'heading_font':'Foo','text_font':''}; event.settings.mail_from='a@b.org'; FormA.Meta.json_fields={'heading_font':'display_settings'}, FormA.Meta.hierarkey_fields=('mail_from',) | settings_snapshot(event, FormA) | data['display_settings.heading_font']=='Foo'; data['display_settings'] không còn khóa 'heading_font' nhưng còn 'text_font'; data['settings.mail_from']=='a@b.org' | Đúng như kết quả mong đợi | Pass |
| U116-BB-02 | forms / settings_keys: P2; path ∈ data (cột JSON): P2; path ∉ data (hierarkey settings): P2 | event.display_settings={} ; default() của field display_settings chứa heading_font=''; event.locales=['en']; settings.footer_text=LazyI18nString({'en':'Hi','de':'Hallo'}); FormA json {'heading_font':'display_settings'} + hierarkey ('footer_text',) | settings_snapshot(event, FormA) | data['display_settings.heading_font'] == giá trị mặc định (''); data['settings.footer_text']=={'en':'Hi'} (chỉ locale của event) | Đúng như kết quả mong đợi | Pass |
| U116-BB-03 | forms / settings_keys: P2; path ∈ data (cột JSON): P3; path ∉ data (hierarkey settings): P3 | get_instance_data()['display_settings']=None; settings.some_file là File tên 'x/y.pdf'; FormA json {'heading_font':'display_settings'} + hierarkey ('some_file',) | settings_snapshot(event, FormA) | data['display_settings.heading_font'] lấy từ default(); data['display_settings']=={}; data['settings.some_file']=='x/y.pdf' | Đúng như kết quả mong đợi | Pass |
| U116-BB-04 | forms / settings_keys: P1 | event với get_instance_data()={'name':{...},'display_settings':{'heading_font':'Foo'}} | settings_snapshot(event) | Trả về đúng dict get_instance_data(), không thêm khóa | Đúng như kết quả mong đợi | Pass |
