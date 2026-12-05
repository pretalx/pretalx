# U180 · `SubmissionSerializer.get_tags`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/api/serializers/submission.py`](../../../../src/pretalx/api/serializers/submission.py) dòng 269–277 |
| Độ phức tạp Radon (CC) | 6 |
| CFG | N = 7 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 8 − 7 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 2 |
| File test | [`test_U180_SubmissionSerializer_get_tags.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U180_SubmissionSerializer_get_tags.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
268      @extend_schema_field(list[int])
269      def get_tags(self, obj):
270          public_tags = self.context.get("public_tags", True)
271          # Use prefetched tags, filter in Python to avoid busting prefetch cache
272          tags = list(obj.tags.all())
273          if public_tags:
274              tags = [tag for tag in tags if tag.is_public]
275          if serializer := self.get_extra_flex_field("tags"):
276              return serializer.to_representation(tags)
277          return [tag.pk for tag in tags]
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L270–273: if public_tags"}
  B2["L274: tags = [tag for tag in tags if tag.is_public]"]
  B3{"L275: if (serializer := self.get_extra_flex_field('tags'))"}
  B4["L276: return serializer.to_representation(tags)"]
  B5["L277: return [tag.pk for tag in tags]"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L273→L274 (Đúng) | U180-WB-02 |
| 2 | L273→L275 (Sai) | U180-WB-01 |
| 3 | L275→L276 (Đúng) | U180-WB-02 |
| 4 | L275→L277 (Sai) | U180-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U180-WB-01 | public_tags=False | expected_pks=[1, 2] ¦ assert serializer.get_tags(_submission_obj(tags=tags)) == expected_pks | L273→L275 (Sai); L275→L277 (Sai) | Pass |
| U180-WB-02 | Kịch bản dựng trong test: submission serializer get tags uses expanded serializer | assert serializer.get_tags(_submission_obj(tags=tags)) == [{"id": 1}] | L273→L274 (Đúng); L275→L276 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U180-WB-01: `Unit/bo_test_c2/test_U180_SubmissionSerializer_get_tags.py::test_submission_serializer_get_tags_returns_pks[False-expected_pks1]`
- U180-WB-02: `Unit/bo_test_c2/test_U180_SubmissionSerializer_get_tags.py::test_submission_serializer_get_tags_uses_expanded_serializer`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
