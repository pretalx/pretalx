# U389 · `TalkSlot.frab_slug`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/schedule/models/slot.py`](../../../../src/pretalx/schedule/models/slot.py) dòng 233–241 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 1 |
| File test | [`test_schedule_models_slot_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_schedule_models_slot_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
232      @cached_property
233      def frab_slug(self):
234          title = re.sub(WHITESPACE_REGEX, "-", self.submission.title)
235          title = title.lower()
236          title = unicodedata.normalize("NFD", title).encode("ASCII", "ignore").decode()
237          title = re.sub(FRAB_SLUG_REGEX, "", title)
238          title = title.strip("-")
239          if title:
240              return f"{self.event.slug}-{self.submission.pk}{self.id_suffix}-{title}"
241          return f"{self.event.slug}-{self.submission.pk}{self.id_suffix}"
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L234–239: if title"}
  B2["L240: return f#quot;{self.event.slug}-{self.submission.pk}{self.id_suf…"]
  B3["L241: return f#quot;{self.event.slug}-{self.submission.pk}{self.id_suf…"]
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
| 1 | L239→L240 (Đúng) | U389-WB-01 |
| 2 | L239→L241 (Sai) | U389-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U389-WB-01 | Kịch bản dựng trong test: talk slot frab slug with and without cleaned title | assert TalkSlot.frab_slug.func(slot_with_title) == "conf-42-0-hello-world-2025"; assert TalkSlot.frab_slug.func(slot_empty_title) == "conf-43" | L239→L240 (Đúng); L239→L241 (Sai) | Pass |

Test tương ứng (pytest node id):

- U389-WB-01: `Unit/whitebox/test_schedule_models_slot_units.py::test_talk_slot_frab_slug_with_and_without_cleaned_title`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
