# U259 · `TalkSlotOrgaSerializer.validate_description`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/api/serializers/schedule.py`](../../../../src/pretalx/api/serializers/schedule.py) dòng 136–141 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U259_TalkSlotOrgaSerializer_validate_description.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U259_TalkSlotOrgaSerializer_validate_description.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
136      def validate_description(self, value):
137          if self.instance and self.instance.submission:
138              raise ValidationError(
139                  "Description can only be edited if there is no submission associated with the slot. Otherwise, update the submission abstract."
140              )
141          return value
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L137: if self.instance and self.instance.submission"}
  B2["L138: raise ValidationError("]
  B3["L141: return value"]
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
| 1 | L137→L138 (Đúng) | U259-WB-02 |
| 2 | L137→L141 (Sai) | U259-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U259-WB-01 | instance=None | assert serializer.validate_description("Coffee break") == "Coffee break" | L137→L141 (Sai) | Pass |
| U259-WB-02 | Kịch bản dựng trong test: talk slot orga serializer validate description rejects submission slot | assert "no submission associated with the slot" in str(exc_info.value); ném ValidationError | L137→L138 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U259-WB-01: `Unit/bo_test_c2/test_U259_TalkSlotOrgaSerializer_validate_description.py::test_talk_slot_orga_serializer_validate_description_allows_break_slot[None]`
- U259-WB-02: `Unit/bo_test_c2/test_U259_TalkSlotOrgaSerializer_validate_description.py::test_talk_slot_orga_serializer_validate_description_rejects_submission_slot`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
