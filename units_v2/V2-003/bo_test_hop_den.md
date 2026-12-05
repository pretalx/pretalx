# Bộ kiểm thử Hộp đen hợp nhất — V2-003 (`SpeakerProfileForm.__init__`)

- **File nguồn:** `src/pretalx/person/interfaces/forms/profile.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_003_SpeakerProfileForm___init.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `is_orga & số named_locales` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số locale: 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `Input [self, event, name, with_email, essential_only, is_orga] → instance`, `with_email & essential_only`, `Input [self, event, name, with_email, essential_only, is_orga] → fallback locale (user.locale thuộc event.locales)`, `tên khởi tạo`, `field_configuration`, `gợi ý biography`, `is_orga với internal_notes`, `bound & lỗi availabilities`, `read_only`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `Input [self, event, name, with_email, essential_only, is_orga] → instance` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: có profile có user; P2: profile managed (user None); P3: None | - | Không có biên số – chỉ phân hoạch |
| `with_email & essential_only` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: with_email True, essential_only False, có instance → hiện email; P2: điều kiện khác → bỏ email | - | Không có biên số – chỉ phân hoạch |
| `is_orga & số named_locales` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: is_orga, >1 locale → hiện locale; P2: còn lại → bỏ locale | - | số locale: 1, 2 |
| `Input [self, event, name, with_email, essential_only, is_orga] → fallback locale (user.locale thuộc event.locales)` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: thuộc; P2: không thuộc → event.locale | - | Không có biên số – chỉ phân hoạch |
| `tên khởi tạo` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: instance.name; P2: tham số name; P3: user.name | - | Không có biên số – chỉ phân hoạch |
| `field_configuration` | float / Decimal (2 chữ số thập phân) | Norm (mặc định hợp lệ) | P1: có → reorder; P2: không → nhãn từ cfp_field_label | - | Không có biên số – chỉ phân hoạch |
| `gợi ý biography` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: có profile khác có bio & đủ điều kiện → BiographyWidget; P2: không | - | Không có biên số – chỉ phân hoạch |
| `is_orga với internal_notes` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: True giữ; P2: False xóa | - | Không có biên số – chỉ phân hoạch |
| `bound & lỗi availabilities` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: lỗi availabilities → data['availabilities'] reset initial; P2: không | - | Không có biên số – chỉ phân hoạch |
| `read_only` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: True (name disabled); P2: False | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U001-BB-01` | Phân hoạch | instance: P1; with_email & essential_only: P1; is_orga & số named_locales: P1; fallback locale (user.locale thuộc event.locales): P1; tên khởi tạo: P1; field_configuration: P2; gợi ý biography: P2; is_orga với internal_notes: P1; bound & lỗi availabilities: P2; read_only: P2 | profile có user email 'u@x.org', user.locale='de', profile.name='Pro'; event locales ['en','de']; cfp đặt nhãn tùy biến biography='Về bạn'; không field_configuration | SpeakerProfileForm(instance=profile, event=E, is_orga=True) | fields['name'].initial=='Pro'; email field có placeholder 'u@x.org' (và help_text 'Leave empty to use the account email address (u@x.org).' nếu field chưa có help_text); locale.choices[0]==('', 'Automatic (Deutsch)') rồi named_locales; có 'internal_notes'; fields['biography'].label=='Về bạn'; biography không dùng BiographyWidget | Đúng như kết quả mong đợi | **Pass** |
| `U001-BB-02` | Phân hoạch | instance: P1; with_email & essential_only: P2; is_orga & số named_locales: P2; tên khởi tạo: P3; field_configuration: P1; gợi ý biography: P1; is_orga với internal_notes: P2; bound & lỗi availabilities: P2; read_only: P2 | profile có user (user.name='UserName'), profile.name rỗng, biography rỗng; user có profile ở event khác với biography 'Old bio'; field_configuration={'a':{'key':'biography'},'b':{'key':'name'}} | SpeakerProfileForm(instance=profile, event=E, with_email=False) | Không có 'email', 'locale', 'internal_notes'; name.initial=='UserName'; thứ tự fields bắt đầu bằng biography rồi name; widget biography là BiographyWidget với suggestions chứa {'biography':'Old bio', 'event_name':...} | Đúng như kết quả mong đợi | **Pass** |
| `U001-BB-03` | Phân hoạch | instance: P2; with_email & essential_only: P1; is_orga & số named_locales: P1; fallback locale (user.locale thuộc event.locales): P2; tên khởi tạo: P1; is_orga với internal_notes: P1; bound & lỗi availabilities: P1; read_only: P1 | profile managed (user None) name='Mgd'; event locales ['en','de'] locale mặc định 'en'; data có availabilities JSON sai | SpeakerProfileForm(data=..., instance=profile, event=E, is_orga=True, read_only=True) | fields['name'].disabled True, initial 'Mgd'; email field không có placeholder (không có account email); locale.choices[0]==('', 'Automatic (English)'); có 'internal_notes'; availabilities không báo lỗi và form.data giữ nguyên giá trị gửi lên (read_only=True làm mọi field bị disabled nên dữ liệu POST bị bỏ qua) | Đúng như kết quả mong đợi | **Pass** |
| `U001-BB-04` | Phân hoạch | instance: P3; with_email & essential_only: P2; is_orga & số named_locales: P2; tên khởi tạo: P2 | - | SpeakerProfileForm(event=E, name='Neu') | 'email' và 'locale' bị bỏ; name.initial=='Neu'; self.user None; không có 'internal_notes' | Đúng như kết quả mong đợi | **Pass** |
| `U001-BB-05` | Biên | is_orga & số named_locales: P1; fallback locale (user.locale thuộc event.locales): P1 (biên số locale=2) | event locales ['en','de'], user.locale='de' | SpeakerProfileForm(instance=p, event=E, is_orga=True) | locale.choices[0] == ('', 'Automatic (Deutsch)'), sau đó là named_locales; có 'internal_notes' | Đúng như kết quả mong đợi | **Pass** |
| `U001-BB-06` | Cận biên | is_orga & số named_locales: P2 (cận biên số locale=1) | event chỉ 1 locale; profile có user | SpeakerProfileForm(instance=p, event=E, is_orga=True) | 'locale' bị bỏ | Đúng như kết quả mong đợi | **Pass** |
