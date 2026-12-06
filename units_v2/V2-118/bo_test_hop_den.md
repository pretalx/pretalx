# Kiểm thử Hộp đen hợp nhất — V2-118 (`LanguageWidgetMixin.optgroups`)

- **File nguồn:** `src/pretalx/orga/forms/widgets.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_118_LanguageWidgetMixin_optgroups.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Danh sách lựa chọn ngôn ngữ (self.choices) | Số lượng phần tử (bước nhảy 1) | 3 lựa chọn | 0 (biên, không thể < 0), 1, 2 (cận biên) |
| Danh sách giá trị đang chọn (value) | Số lượng phần tử (bước nhảy 1) | 2 giá trị | 0 (biên, không thể < 0), 1, 2 (cận biên) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Tên trường HTML (name), Thuộc tính HTML bổ sung (attrs).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách lựa chọn ngôn ngữ (self.choices) | P1: rỗng []; P2: chỉ gồm ngôn ngữ chính thức (official=True); P3: chỉ gồm ngôn ngữ cộng đồng (official=False hoặc thiếu khóa); P4: gồm cả chính thức và cộng đồng | P5: chứa mã ngôn ngữ không có trong settings.LANGUAGES_INFORMATION (ném KeyError) |
| Tên trường HTML (name) | P1: chuỗi tên trường hợp lệ (ví dụ 'locale') | — |
| Danh sách giá trị đang chọn (value) | P1: chứa str(option_value); P2: không chứa str(option_value) hoặc rỗng | — |
| Thuộc tính HTML bổ sung (attrs) | P1: None; P2: dict thuộc tính HTML truyền vào create_option | — |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-118-BB-01` | Phân hoạch | self.choices: P1; value: P2; attrs: P1 | LANGUAGES_INFORMATION có en, vi | optgroups(self, 'locale', []) với choices=[] | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-118-BB-02` | Phân hoạch | self.choices: P2; value: P1; attrs: P1 | en là official=True | optgroups(self, 'locale', ['en']) với choices=[('en', 'English')] | 1 nhóm official tại index 0, option 'en' có selected=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-118-BB-03` | Phân hoạch | self.choices: P3; value: P2; attrs: P1 | vi là official=False | optgroups(self, 'locale', []) với choices=[('vi', 'Vietnamese')] | 1 nhóm community tại index 0, option 'vi' có selected=False | Đúng như kết quả mong đợi | **Pass** |
| `V2-118-BB-04` | Phân hoạch | self.choices: P4; value: P1+P2; attrs: P2 | en official, vi community | optgroups(self, 'locale', ['vi'], attrs={'class': 'lang'}) với choices=[('en', 'English'), ('vi', 'Vietnamese')] | 2 nhóm: official (index 0, selected=False) và community (index 1, selected=True), truyền attrs={'class': 'lang'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-118-BB-05` | Phân hoạch | self.choices: P5; value: P2; attrs: P1 | 'xx' không có trong LANGUAGES_INFORMATION | optgroups(self, 'locale', []) với choices=[('xx', 'Unknown')] | Ném KeyError | Đúng như kết quả mong đợi | **Pass** |
| `V2-118-BB-06` | Biên | số phần tử self.choices: 0 (min) | LANGUAGES_INFORMATION hợp lệ | choices=[], value=[] | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-118-BB-07` | Cận biên | số phần tử self.choices: 1 (min+1) | en official | choices=[('en', 'English')], value=[] | 1 nhóm chứa 1 option tại index=0 | Đúng như kết quả mong đợi | **Pass** |
| `V2-118-BB-08` | Cận biên | số phần tử self.choices: 2 (vòng lặp 2 lần) | en, de đều official | choices=[('en', 'English'), ('de', 'German')], value=['en', 'de'] | 1 nhóm official chứa 2 option (index=0, 1), cả hai selected=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-118-BB-09` | Biên | số phần tử value: 0 (min) | en, vi hợp lệ | choices=[('en', 'English'), ('vi', 'Vietnamese')], value=[] | Không có option nào selected=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-118-BB-10` | Cận biên | số phần tử value: 1 (min+1) | en, vi hợp lệ | choices=[('en', 'English'), ('vi', 'Vietnamese')], value=['en'] | Chỉ option 'en' có selected=True, 'vi' có selected=False | Đúng như kết quả mong đợi | **Pass** |
| `V2-118-BB-11` | Cận biên | số phần tử value: 2 | en, vi hợp lệ | choices=[('en', 'English'), ('vi', 'Vietnamese')], value=['en', 'vi'] | Cả option 'en' và 'vi' đều có selected=True | Đúng như kết quả mong đợi | **Pass** |
