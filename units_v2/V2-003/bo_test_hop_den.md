# Kiểm thử Hộp đen hợp nhất — V2-003 (`SpeakerProfileForm.__init__`)

- **File nguồn:** `src/pretalx/person/interfaces/forms/profile.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_003_SpeakerProfileForm___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`: `is_orga=True`, `essential_only=False`, có `instance`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số ngôn ngữ của sự kiện | Số lượng phần tử (bước nhảy 1) | 3 ngôn ngữ | 0 ngôn ngữ (cận dưới), 1 ngôn ngữ (biên), 2 ngôn ngữ (cận trên) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Hồ sơ diễn giả truyền vào, Cờ hiển thị email, Chế độ chỉ trường thiết yếu, Quyền ban tổ chức, Ngôn ngữ tài khoản người dùng, Tham số tên truyền vào, Cấu hình thứ tự trường, Tiểu sử ở sự kiện khác của diễn giả, Dữ liệu lịch rảnh gửi lên, Chế độ chỉ đọc.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số ngôn ngữ của sự kiện | P1: Đúng 1 ngôn ngữ; P2: Từ 2 ngôn ngữ trở lên | I1: 0 ngôn ngữ (danh sách rỗng) |
| Hồ sơ diễn giả truyền vào (instance) | P1: Hồ sơ gắn tài khoản người dùng; P2: Hồ sơ quản lý không gắn tài khoản; P3: Không có hồ sơ (None) | — |
| Cờ hiển thị email (with_email) | P1: Bật (True); P2: Tắt (False) | — |
| Chế độ chỉ trường thiết yếu (essential_only) | P1: Tắt (False); P2: Bật (True) | — |
| Quyền ban tổ chức (is_orga) | P1: Bật (True); P2: Tắt (False) | — |
| Ngôn ngữ tài khoản người dùng | P1: Thuộc danh sách ngôn ngữ sự kiện; P2: Không thuộc danh sách ngôn ngữ sự kiện hoặc không có tài khoản | — |
| Tham số tên truyền vào (name) | P1: Không truyền (lấy từ hồ sơ hoặc tài khoản); P2: Có truyền chuỗi tên | — |
| Cấu hình thứ tự trường (field_configuration) | P1: Có cấu hình (sắp xếp lại thứ tự); P2: Không có cấu hình (đặt nhãn theo CfP) | — |
| Tiểu sử ở sự kiện khác của diễn giả | P1: Có tiểu sử khác (hiển thị gợi ý); P2: Không có tiểu sử khác | — |
| Dữ liệu lịch rảnh gửi lên (availabilities) | P1: Không gửi dữ liệu hoặc dữ liệu hợp lệ | I1: Chuỗi JSON lịch rảnh sai định dạng |
| Chế độ chỉ đọc (read_only) | P1: Tắt (cho phép chỉnh sửa); P2: Bật (khóa trường tên) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-003-BB-01` | Phân hoạch | instance: P1; with_email: P1; essential_only: P1; is_orga: P1; Số ngôn ngữ: P2; Ngôn ngữ tài khoản: P1; name: P1; field_configuration: P2; Tiểu sử khác: P2; availabilities: P1; read_only: P1 | profile có user email 'u@x.org', user.locale='de', profile.name='Pro'; event locales ['en','de']; cfp đặt nhãn tùy biến biography='Về bạn'; không field_configuration | SpeakerProfileForm(instance=profile, event=E, is_orga=True) | fields['name'].initial=='Pro'; email field có placeholder 'u@x.org' (và help_text 'Leave empty to use the account email address (u@x.org).' nếu field chưa có help_text); locale.choices[0]==('', 'Automatic (Deutsch)') rồi named_locales; có 'internal_notes'; fields['biography'].label=='Về bạn'; biography không dùng BiographyWidget | Đúng như kết quả mong đợi | **Pass** |
| `V2-003-BB-02` | Phân hoạch | instance: P1; with_email: P2; essential_only: P1; is_orga: P2; Số ngôn ngữ: P2; name: P1; field_configuration: P1; Tiểu sử khác: P1; availabilities: P1; read_only: P1 | profile có user (user.name='UserName'), profile.name rỗng, biography rỗng; user có profile ở event khác với biography 'Old bio'; field_configuration=[{'key':'biography'},{'key':'name'}] | SpeakerProfileForm(instance=profile, event=E, with_email=False) | Không có 'email', 'locale', 'internal_notes'; name.initial=='UserName'; thứ tự fields bắt đầu bằng biography rồi name; widget biography là BiographyWidget với suggestions chứa {'biography':'Old bio', 'event_name':...} | Đúng như kết quả mong đợi | **Pass** |
| `V2-003-BB-03` | Phân hoạch | instance: P2; with_email: P1; essential_only: P1; is_orga: P1; Số ngôn ngữ: P2; Ngôn ngữ tài khoản: P2; name: P1; availabilities: I1; read_only: P2 | profile managed (user None) name='Mgd'; event locales ['en','de'] locale mặc định 'en'; data có availabilities JSON sai | SpeakerProfileForm(data=..., instance=profile, event=E, is_orga=True, read_only=True) | fields['name'].disabled True, initial 'Mgd'; email field không có placeholder (không có account email); locale.choices[0]==('', 'Automatic (English)'); có 'internal_notes'; availabilities không báo lỗi và form.data giữ nguyên giá trị gửi lên (read_only=True làm mọi field bị disabled nên dữ liệu POST bị bỏ qua) | Đúng như kết quả mong đợi | **Pass** |
| `V2-003-BB-04` | Phân hoạch | instance: P3; with_email: P1; is_orga: P2; name: P2 | - | SpeakerProfileForm(event=E, name='Neu') | 'email' và 'locale' bị bỏ; name.initial=='Neu'; self.user None; không có 'internal_notes' | Đúng như kết quả mong đợi | **Pass** |
| `V2-003-BB-05` | Cận biên | Số ngôn ngữ của sự kiện: 0 ngôn ngữ (cận dưới B - 1) | is_orga=True, essential_only=False, profile có user (điều kiện nền nom); event có 0 ngôn ngữ (locales=[]) | SpeakerProfileForm(instance=p, event=E, is_orga=True) | Trường 'locale' bị bỏ khỏi form | Đúng như kết quả mong đợi | **Pass** |
| `V2-003-BB-06` | Biên | Số ngôn ngữ của sự kiện: 1 ngôn ngữ (biên B) | is_orga=True, essential_only=False, profile có user (điều kiện nền nom); event có 1 ngôn ngữ (locales=['en']) | SpeakerProfileForm(instance=p, event=E, is_orga=True) | Trường 'locale' bị bỏ khỏi form | Đúng như kết quả mong đợi | **Pass** |
| `V2-003-BB-07` | Cận biên | Số ngôn ngữ của sự kiện: 2 ngôn ngữ (cận trên B + 1) | is_orga=True, essential_only=False, profile có user locale='de' (điều kiện nền nom); event có 2 ngôn ngữ (locales=['en','de']) | SpeakerProfileForm(instance=p, event=E, is_orga=True) | locale.choices[0] == ('', 'Automatic (Deutsch)'), sau đó là named_locales; có 'internal_notes' | Đúng như kết quả mong đợi | **Pass** |
