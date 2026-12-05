# U120 · `Event.clean`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/event/models/event.py`](../../../../src/pretalx/event/models/event.py) dòng 465–481 |
| Độ phức tạp Radon (CC) | 9 |
| CFG | N = 8 nút, E = 10 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 10 − 8 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 3 |
| File test | [`test_event_models_event_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_event_models_event_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
465      def clean(self):
466          super().clean()
467          if self.slug:
468              self.slug = self.slug.lower()
469          validate_event_slug_unique(
470              self.slug, exclude_event=None if self._state.adding else self
471          )
472          if self.date_from and self.date_to and self.date_from > self.date_to:
473              raise ValidationError({"date_from": phrases.orga.event_date_start_invalid})
474          if self.locale and self.locales and self.locale not in self.locales:
475              raise ValidationError(
476                  {
477                      "locale": _(
478                          "Your default language needs to be one of your active languages."
479                      )
480                  }
481              )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L466–467: if self.slug"}
  B2["L468: self.slug = self.slug.lower()"]
  B3{"L469–472: if self.date_from and self.date_to and (self.date_from #gt; se…"}
  B4["L473: raise ValidationError({#quot;date_from#quot;: phrases.orga.event_date…"]
  B5{"L474: if self.locale and self.locales and (self.locale not in sel…"}
  B6["L475: raise ValidationError("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> EXIT
  B6 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L467→L468 (Đúng) | U120-WB-03, U120-WB-02, U120-WB-01 |
| 2 | L467→L469 (Sai) | U120-WB-01 |
| 3 | L472→L473 (Đúng) | U120-WB-02 |
| 4 | L472→L474 (Sai) | U120-WB-03, U120-WB-01 |
| 5 | L474→L475 (Đúng) | U120-WB-03 |
| 6 | L474→thoát hàm (Sai) | U120-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U120-WB-01 | Kịch bản dựng trong test: normalises slug and validates uniqueness | assert ev_new.slug == "myevent"; assert calls[0] == ("myevent", None); assert ev_existing.slug == ""; … (+1 assert) | L467→L468 (Đúng); L467→L469 (Sai); L472→L474 (Sai); L474→thoát hàm (Sai) | Pass |
| U120-WB-02 | Kịch bản dựng trong test: rejects date from after date to | assert "date_from" in exc_info.value.message_dict; ném ValidationError | L467→L468 (Đúng); L472→L473 (Đúng) | Pass |
| U120-WB-03 | Kịch bản dựng trong test: rejects locale not in locales | assert "locale" in exc_info.value.message_dict; ném ValidationError | L467→L468 (Đúng); L472→L474 (Sai); L474→L475 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U120-WB-01: `Unit/whitebox/test_event_models_event_units.py::test_event_clean_normalises_slug_and_validates_uniqueness`
- U120-WB-02: `Unit/whitebox/test_event_models_event_units.py::test_event_clean_rejects_date_from_after_date_to`
- U120-WB-03: `Unit/whitebox/test_event_models_event_units.py::test_event_clean_rejects_locale_not_in_locales`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
