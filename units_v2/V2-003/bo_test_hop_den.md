# Kiểm thử Hộp đen hợp nhất — V2-003 (`SpeakerProfileForm.__init__`)

- **File nguồn:** `src/pretalx/person/interfaces/forms/profile.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_003_SpeakerProfileForm___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Is_orga & số named_locales | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | số locale: 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Instance, With_email & essential_only, Fallback locale (user.locale thuộc event.locales), Tên khởi tạo, Field_configuration, Gợi ý biography, Is_orga với internal_notes, Bound & lỗi availabilities, Read_only.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Instance | P1: có profile có user; P2: profile managed (user None); P3: None | — |
| With_email & essential_only | P1: with_email True, essential_only False, có instance → hiện email; P2: điều kiện khác → bỏ email | — |
| Is_orga & số named_locales | P1: is_orga, >1 locale → hiện locale; P2: còn lại → bỏ locale | — |
| Fallback locale (user.locale thuộc event.locales) | P1: thuộc; P2: không thuộc → event.locale | — |
| Tên khởi tạo | P1: instance.name; P2: tham số name; P3: user.name | — |
| Field_configuration | P1: có → reorder; P2: không → nhãn từ cfp_field_label | — |
| Gợi ý biography | P1: có profile khác có bio & đủ điều kiện → BiographyWidget; P2: không | — |
| Is_orga với internal_notes | P1: True giữ; P2: False xóa | — |
| Bound & lỗi availabilities | P1: lỗi availabilities → data['availabilities'] reset initial; P2: không | — |
| Read_only | P1: True (name disabled); P2: False | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U001-BB-01` | Phân hoạch | instance: P1; with_email & essential_only: P1; is_orga & số named_locales: P1; fallback locale (user.locale thuộc event.locales): P1; tên khởi tạo: P1; field_configuration: P2; gợi ý biography: P2; is_orga với internal_notes: P1; bound & lỗi availabilities: P2; read_only: P2 | profile có user email 'u@x.org', user.locale='de', profile.name='Pro'; event locales ['en','de']; cfp đặt nhãn tùy biến biography='Về bạn'; không field_configuration | SpeakerProfileForm(instance=profile, event=E, is_orga=True) | fields['name'].initial=='Pro'; email field có placeholder 'u@x.org' (và help_text 'Leave empty to use the account email address (u@x.org).' nếu field chưa có help_text); locale.choices[0]==('', 'Automatic (Deutsch)') rồi named_locales; có 'internal_notes'; fields['biography'].label=='Về bạn'; biography không dùng BiographyWidget | Đúng như kết quả mong đợi | **Pass** |
| `U001-BB-02` | Phân hoạch | instance: P1; with_email & essential_only: P2; is_orga & số named_locales: P2; tên khởi tạo: P3; field_configuration: P1; gợi ý biography: P1; is_orga với internal_notes: P2; bound & lỗi availabilities: P2; read_only: P2 | profile có user (user.name='UserName'), profile.name rỗng, biography rỗng; user có profile ở event khác với biography 'Old bio'; field_configuration={'a':{'key':'biography'},'b':{'key':'name'}} | SpeakerProfileForm(instance=profile, event=E, with_email=False) | Không có 'email', 'locale', 'internal_notes'; name.initial=='UserName'; thứ tự fields bắt đầu bằng biography rồi name; widget biography là BiographyWidget với suggestions chứa {'biography':'Old bio', 'event_name':...} | Đúng như kết quả mong đợi | **Pass** |
| `U001-BB-03` | Phân hoạch | instance: P2; with_email & essential_only: P1; is_orga & số named_locales: P1; fallback locale (user.locale thuộc event.locales): P2; tên khởi tạo: P1; is_orga với internal_notes: P1; bound & lỗi availabilities: P1; read_only: P1 | profile managed (user None) name='Mgd'; event locales ['en','de'] locale mặc định 'en'; data có availabilities JSON sai | SpeakerProfileForm(data=..., instance=profile, event=E, is_orga=True, read_only=True) | fields['name'].disabled True, initial 'Mgd'; email field không có placeholder (không có account email); locale.choices[0]==('', 'Automatic (English)'); có 'internal_notes'; availabilities không báo lỗi và form.data giữ nguyên giá trị gửi lên (read_only=True làm mọi field bị disabled nên dữ liệu POST bị bỏ qua) | Đúng như kết quả mong đợi | **Pass** |
| `U001-BB-04` | Phân hoạch | instance: P3; with_email & essential_only: P2; is_orga & số named_locales: P2; tên khởi tạo: P2 | - | SpeakerProfileForm(event=E, name='Neu') | 'email' và 'locale' bị bỏ; name.initial=='Neu'; self.user None; không có 'internal_notes' | Đúng như kết quả mong đợi | **Pass** |
| `U001-BB-05` | Biên | is_orga & số named_locales: P1; fallback locale (user.locale thuộc event.locales): P1 (biên số locale=2) | event locales ['en','de'], user.locale='de' | SpeakerProfileForm(instance=p, event=E, is_orga=True) | locale.choices[0] == ('', 'Automatic (Deutsch)'), sau đó là named_locales; có 'internal_notes' | Đúng như kết quả mong đợi | **Pass** |
| `U001-BB-06` | Cận biên | is_orga & số named_locales: P2 (cận biên số locale=1) | event chỉ 1 locale; profile có user | SpeakerProfileForm(instance=p, event=E, is_orga=True) | 'locale' bị bỏ | Đúng như kết quả mong đợi | **Pass** |
