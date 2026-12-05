# U001 · `SpeakerProfileForm.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/interfaces/forms/profile.py` (dòng 31–150)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U001_SpeakerProfileForm___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `is_orga & số named_locales`, `Input [self, event, name, with_email, essential_only, is_orga] → instance`, `with_email & essential_only`, `Input [self, event, name, with_email, essential_only, is_orga] → fallback locale (user.locale thuộc event.locales)`, `tên khởi tạo`, `field_configuration`, `gợi ý biography`, `is_orga với internal_notes`, `bound & lỗi availabilities`, `read_only`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`is_orga & số named_locales`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [self, event, name, with_email, essential_only, is_orga] → instance | P1: có profile có user; P2: profile managed (user None); P3: None | - | không có biên số – chỉ phân hoạch |
| with_email & essential_only | P1: with_email True, essential_only False, có instance → hiện email; P2: điều kiện khác → bỏ email | - | không có biên số – chỉ phân hoạch |
| is_orga & số named_locales | P1: is_orga, >1 locale → hiện locale; P2: còn lại → bỏ locale | - | số locale: 1, 2 |
| Input [self, event, name, with_email, essential_only, is_orga] → fallback locale (user.locale thuộc event.locales) | P1: thuộc; P2: không thuộc → event.locale | - | không có biên số – chỉ phân hoạch |
| tên khởi tạo | P1: instance.name; P2: tham số name; P3: user.name | - | không có biên số – chỉ phân hoạch |
| field_configuration | P1: có → reorder; P2: không → nhãn từ cfp_field_label | - | không có biên số – chỉ phân hoạch |
| gợi ý biography | P1: có profile khác có bio & đủ điều kiện → BiographyWidget; P2: không | - | không có biên số – chỉ phân hoạch |
| is_orga với internal_notes | P1: True giữ; P2: False xóa | - | không có biên số – chỉ phân hoạch |
| bound & lỗi availabilities | P1: lỗi availabilities → data['availabilities'] reset initial; P2: không | - | không có biên số – chỉ phân hoạch |
| read_only | P1: True (name disabled); P2: False | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U001-BB-01 | instance: P1; with_email & essential_only: P1; is_orga & số named_locales: P1; fallback locale (user.locale thuộc event.locales): P1; tên khởi tạo: P1; field_configuration: P2; gợi ý biography: P2; is_orga với internal_notes: P1; bound & lỗi availabilities: P2; read_only: P2 | profile có user email 'u@x.org', user.locale='de', profile.name='Pro'; event locales ['en','de']; cfp đặt nhãn tùy biến biography='Về bạn'; không field_configuration | SpeakerProfileForm(instance=profile, event=E, is_orga=True) | fields['name'].initial=='Pro'; email field có placeholder 'u@x.org' (và help_text 'Leave empty to use the account email address (u@x.org).' nếu field chưa có help_text); locale.choices[0]==('', 'Automatic (Deutsch)') rồi named_locales; có 'internal_notes'; fields['biography'].label=='Về bạn'; biography không dùng BiographyWidget | Đúng như kết quả mong đợi | Pass |
| U001-BB-02 | instance: P1; with_email & essential_only: P2; is_orga & số named_locales: P2; tên khởi tạo: P3; field_configuration: P1; gợi ý biography: P1; is_orga với internal_notes: P2; bound & lỗi availabilities: P2; read_only: P2 | profile có user (user.name='UserName'), profile.name rỗng, biography rỗng; user có profile ở event khác với biography 'Old bio'; field_configuration={'a':{'key':'biography'},'b':{'key':'name'}} | SpeakerProfileForm(instance=profile, event=E, with_email=False) | Không có 'email', 'locale', 'internal_notes'; name.initial=='UserName'; thứ tự fields bắt đầu bằng biography rồi name; widget biography là BiographyWidget với suggestions chứa {'biography':'Old bio', 'event_name':...} | Đúng như kết quả mong đợi | Pass |
| U001-BB-03 | instance: P2; with_email & essential_only: P1; is_orga & số named_locales: P1; fallback locale (user.locale thuộc event.locales): P2; tên khởi tạo: P1; is_orga với internal_notes: P1; bound & lỗi availabilities: P1; read_only: P1 | profile managed (user None) name='Mgd'; event locales ['en','de'] locale mặc định 'en'; data có availabilities JSON sai | SpeakerProfileForm(data=..., instance=profile, event=E, is_orga=True, read_only=True) | fields['name'].disabled True, initial 'Mgd'; email field không có placeholder (không có account email); locale.choices[0]==('', 'Automatic (English)'); có 'internal_notes'; availabilities không báo lỗi và form.data giữ nguyên giá trị gửi lên (read_only=True làm mọi field bị disabled nên dữ liệu POST bị bỏ qua) | Đúng như kết quả mong đợi | Pass |
| U001-BB-04 | instance: P3; with_email & essential_only: P2; is_orga & số named_locales: P2; tên khởi tạo: P2 | - | SpeakerProfileForm(event=E, name='Neu') | 'email' và 'locale' bị bỏ; name.initial=='Neu'; self.user None; không có 'internal_notes' | Đúng như kết quả mong đợi | Pass |
