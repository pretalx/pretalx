# U301 · `SpeakerAvailabilityForm.save`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/person/interfaces/forms/profile.py`](../../../../src/pretalx/person/interfaces/forms/profile.py) dòng 200–209 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U301_SpeakerAvailabilityForm_save.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U301_SpeakerAvailabilityForm_save.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
200      def save(self):
201          if (
202              not getattr(self, "cleaned_data", None)
203              or "availabilities" not in self.fields
204          ):
205              return None
206          self.fields["availabilities"].save(
207              self.speaker, self.cleaned_data.get("availabilities")
208          )
209          return self.speaker
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L201: if not getattr(self, 'cleaned_data', None) or 'availabiliti…"}
  B2["L205: return None"]
  B3["L206–209: self.fields[#quot;availabilit… … return self.speaker"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L201→L205 (Đúng) | U301-WB-02 |
| 2 | L201→L206 (Sai) | U301-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U301-WB-01 | Kịch bản dựng trong test: speaker availability form save persists availabilities | assert result is speaker; assert field.saved_calls == [(speaker, ["slot-1"])] | L201→L206 (Sai) | Pass |
| U301-WB-02 | Kịch bản dựng trong test: speaker availability form save returns none when uncleaned or missing field | assert form.save() is None | L201→L205 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U301-WB-01: `Unit/bo_test_c2/test_U301_SpeakerAvailabilityForm_save.py::test_speaker_availability_form_save_persists_availabilities`
- U301-WB-02: `Unit/bo_test_c2/test_U301_SpeakerAvailabilityForm_save.py::test_speaker_availability_form_save_returns_none_when_uncleaned_or_missing_field`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
