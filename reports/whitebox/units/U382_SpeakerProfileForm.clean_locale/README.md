# U382 · `SpeakerProfileForm.clean_locale`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/person/interfaces/forms/profile.py`](../../../../src/pretalx/person/interfaces/forms/profile.py) dòng 155–156 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_U382_SpeakerProfileForm_clean_locale.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U382_SpeakerProfileForm_clean_locale.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
155      def clean_locale(self):
156          return self.cleaned_data.get("locale") or None
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L156: return self.cleaned_data.get(#quot;locale#quot;) or None"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `self.cleaned_data.get("locale")` (L156) | toán hạng or | Đúng: U382-WB-02 | Sai: U382-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U382-WB-01 | raw_locale='' | expected=None ¦ assert form.clean_locale() == expected | self.cleaned_data.get("locale") = Sai | Pass |
| U382-WB-02 | raw_locale='de' | expected='de' ¦ assert form.clean_locale() == expected | self.cleaned_data.get("locale") = Đúng | Pass |

Test tương ứng (pytest node id):

- U382-WB-01: `Unit/bo_test_c2/test_U382_SpeakerProfileForm_clean_locale.py::test_speaker_profile_form_clean_locale[-None]`
- U382-WB-02: `Unit/bo_test_c2/test_U382_SpeakerProfileForm_clean_locale.py::test_speaker_profile_form_clean_locale[de-de]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
