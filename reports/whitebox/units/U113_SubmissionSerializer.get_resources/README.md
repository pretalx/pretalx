# U113 · `SubmissionSerializer.get_resources`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/api/serializers/submission.py`](../../../../src/pretalx/api/serializers/submission.py) dòng 280–289 |
| Độ phức tạp Radon (CC) | 9 |
| CFG | N = 7 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 8 − 7 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 2 |
| File test | [`test_U113_SubmissionSerializer_get_resources.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U113_SubmissionSerializer_get_resources.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
279      @extend_schema_field(list[int])
280      def get_resources(self, obj):
281          public_resources = self.context.get("public_resources", True)
282          # Use prefetched resources, filter in Python to avoid busting prefetch cache
283          resources = [r for r in obj.resources.all() if r.url]
284          if public_resources:
285              resources = [r for r in resources if r.is_public]
286          resources.sort(key=lambda r: r.link or "")
287          if serializer := self.get_extra_flex_field("resources"):
288              return serializer.to_representation(resources)
289          return [r.pk for r in resources]
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L281–284: if public_resources"}
  B2["L285: resources = [r for r in resources if r.is_public]"]
  B3{"L286–287: if (serializer := self.get_extra_flex_field('resources'))"}
  B4["L288: return serializer.to_representation(resources)"]
  B5["L289: return [r.pk for r in resources]"]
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
| 1 | L284→L285 (Đúng) | U113-WB-02 |
| 2 | L284→L286 (Sai) | U113-WB-01 |
| 3 | L287→L288 (Đúng) | U113-WB-02 |
| 4 | L287→L289 (Sai) | U113-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U113-WB-01 | public_resources=False | expected_pks=[2, 3, 1] ¦ assert ( serializer.get_resources(_submission_obj(resources=resources)) == expected_pks ) | L284→L286 (Sai); L287→L289 (Sai) | Pass |
| U113-WB-02 | Kịch bản dựng trong test: submission serializer get resources uses expanded serializer | assert serializer.get_resources(_submission_obj(resources=resources)) == [{"id": 1}] | L284→L285 (Đúng); L287→L288 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U113-WB-01: `Unit/bo_test_c2/test_U113_SubmissionSerializer_get_resources.py::test_submission_serializer_get_resources_filters_sorts_and_returns_pks[False-expected_pks1]`
- U113-WB-02: `Unit/bo_test_c2/test_U113_SubmissionSerializer_get_resources.py::test_submission_serializer_get_resources_uses_expanded_serializer`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
