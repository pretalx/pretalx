# U349 · `EventForm._init_attendee_signup_fields`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/event/interfaces/forms/event.py`](../../../../src/pretalx/event/interfaces/forms/event.py) dòng 250–268 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_event_forms_event_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_event_forms_event_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
250      def _init_attendee_signup_fields(self):
251          self.fields[
252              "attendee_signup_types"
253          ].queryset = self.instance.submission_types.all()
254          self.initial["attendee_signup_types"] = list(
255              self.instance.submission_types.filter(
256                  attendee_signup_required=True
257              ).values_list("pk", flat=True)
258          )
259  
260          if not self.instance.get_feature_flag("use_tracks"):
261              del self.fields["attendee_signup_tracks"]
262          else:
263              self.fields["attendee_signup_tracks"].queryset = self.instance.tracks.all()
264              self.initial["attendee_signup_tracks"] = list(
265                  self.instance.tracks.filter(attendee_signup_required=True).values_list(
266                      "pk", flat=True
267                  )
268              )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L251–260: if not self.instance.get_feature_flag('use_tracks')"}
  B2["L261: del self.fields[#quot;attendee_signup_tracks#quot;]"]
  B3["L263–264: self.fields[#quot;attendee_si… … self.initial[#quot;attendee_s…"]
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
| 1 | L260→L261 (Đúng) | U349-WB-02 |
| 2 | L260→L263 (Sai) | U349-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U349-WB-01 | Kịch bản dựng trong test: event form init with fonts tracks custom domain and non admin | assert "featured_sessions_text" in form.fields; assert form.fields["slug"].widget.addon_before == "https://conf.example.com/"; assert form.fields["slug"].disabled is True; … (+4 assert) | L260→L263 (Sai) | Pass |
| U349-WB-02 | Kịch bản dựng trong test: event form init without fonts tracks featured and as admin | assert "featured_sessions_text" not in form.fields; assert form.fields["slug"].disabled is False; assert "heading_font" not in form.fields; … (+2 assert) | L260→L261 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U349-WB-01: `Unit/whitebox/test_event_forms_event_units.py::test_event_form_init_with_fonts_tracks_custom_domain_and_non_admin`
- U349-WB-02: `Unit/whitebox/test_event_forms_event_units.py::test_event_form_init_without_fonts_tracks_featured_and_as_admin`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
