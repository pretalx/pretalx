# U387 · `Schedule.previous_schedule`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/schedule/models/schedule.py`](../../../../src/pretalx/schedule/models/schedule.py) dòng 114–118 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U387_Schedule_previous_schedule.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U387_Schedule_previous_schedule.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
113      @cached_property
114      def previous_schedule(self):
115          queryset = self.event.schedules.exclude(pk=self.pk)
116          if self.published:
117              queryset = queryset.filter(published__lt=self.published)
118          return queryset.order_by("-published").first()
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L115–116: if self.published"}
  B2["L117: queryset = queryset.filter(published__lt=self.published)"]
  B3["L118: return queryset.order_by(#quot;-published#quot;).first()"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L116→L117 (Đúng) | U387-WB-01 |
| 2 | L116→L118 (Sai) | U387-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U387-WB-01 | Kịch bản dựng trong test: with published filters earlier | assert result is prev; assert query.calls == [ ("exclude", {"pk": 2}), ("filter", {"published__lt": published}), ("order_by", ("-published",)), ] | L116→L117 (Đúng) | Pass |
| U387-WB-02 | Kịch bản dựng trong test: without published skips published filter | assert result is prev; assert query.calls == [ ("exclude", {"pk": 3}), ("order_by", ("-published",)), ] | L116→L118 (Sai) | Pass |

Test tương ứng (pytest node id):

- U387-WB-01: `Unit/bo_test_c2/test_U387_Schedule_previous_schedule.py::test_previous_schedule_with_published_filters_earlier`
- U387-WB-02: `Unit/bo_test_c2/test_U387_Schedule_previous_schedule.py::test_previous_schedule_without_published_skips_published_filter`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
