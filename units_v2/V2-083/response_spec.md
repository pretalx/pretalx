# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-083` (`AddSpeakerForm.clean_speaker`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/forms/submission.py`

Dưới đây là đặc tả Input / Output của unit `AddSpeakerForm.clean_speaker` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-083 `AddSpeakerForm.clean_speaker`
`orga/forms/submission.py:167-185` · phương thức · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.cleaned_data.get("speaker")` | thuộc tính `self` | str \| None | `None`, `""` hoặc chuỗi chỉ khoảng trắng; chuỗi bắt đầu bằng `"profile:<code>"` (có thể có khoảng trắng đầu/cuối); chuỗi địa chỉ email hợp lệ hoặc không hợp lệ |
| `self.standalone` | thuộc tính `self` | bool | `True` (chế độ thêm diễn giả độc lập, không cho chọn profile có sẵn); `False` (cho phép chọn profile có sẵn) |
| `self.event` & kết quả truy vấn `SpeakerProfile.objects.filter(event=self.event, code__iexact=code)` | thuộc tính `self` / CSDL | Event / SpeakerProfile \| None | tìm thấy `SpeakerProfile` khớp `event` và `code` (không phân biệt hoa thường); hoặc `None` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Sau khi `.strip()`, giá trị rỗng (`""` / `None`) | Trả về `None` |
| Bắt đầu bằng `"profile:"` và `self.standalone == True` | Ném `forms.ValidationError("This speaker already exists.")` |
| Bắt đầu bằng `"profile:"`, `self.standalone == False`, không tìm thấy `SpeakerProfile` | Ném `forms.ValidationError("This speaker profile does not exist (anymore).")` |
| Bắt đầu bằng `"profile:"`, `self.standalone == False`, tìm thấy `SpeakerProfile` | Trả về đối tượng `profile` |
| Không bắt đầu bằng `"profile:"`, chuỗi là email hợp lệ | Trả về chuỗi email đã làm sạch qua `forms.EmailField().clean(value)` |
| Không bắt đầu bằng `"profile:"`, chuỗi không phải email hợp lệ | Ném `forms.ValidationError` từ `forms.EmailField().clean(value)` |
