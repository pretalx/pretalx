# U225 · `ScheduleMixin.get_object`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/agenda/views/schedule.py`](../../../../src/pretalx/agenda/views/schedule.py) dòng 59–72 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 7 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 8 − 7 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 2 |
| File test | [`test_U225_ScheduleMixin_get_object.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U225_ScheduleMixin_get_object.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
59      def get_object(self):
60          schedule = None
61          if self.version:
62              with suppress(Exception):
63                  schedule = (
64                      self.request.event.schedules.filter(version__iexact=self.version)
65                      .select_related("event")
66                      .first()
67                  )
68          schedule = schedule or self.request.event.current_schedule
69          if schedule:
70              # make use of existing caches and prefetches
71              schedule.event = self.request.event
72          return schedule
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L60–61: if self.version"}
  B2["L62–63: with suppress(Exception): … schedule = ("]
  B3{"L68–69: if schedule"}
  B4["L71: schedule.event = self.request.event"]
  B5["L72: return schedule"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L61→L62 (Đúng) | U225-WB-01 |
| 2 | L61→L68 (Sai) | U225-WB-02 |
| 3 | L69→L71 (Đúng) | U225-WB-01 |
| 4 | L69→L72 (Sai) | U225-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U225-WB-01 | Kịch bản dựng trong test: schedule mixin get object falls back when version not found | assert result is current_schedule; assert result.event is event | L61→L62 (Đúng); L69→L71 (Đúng) | Pass |
| U225-WB-02 | Kịch bản dựng trong test: schedule mixin get object returns none without version or current | assert mixin.get_object() is None | L61→L68 (Sai); L69→L72 (Sai) | Pass |

Test tương ứng (pytest node id):

- U225-WB-01: `Unit/bo_test_c2/test_U225_ScheduleMixin_get_object.py::test_schedule_mixin_get_object_falls_back_when_version_not_found`
- U225-WB-02: `Unit/bo_test_c2/test_U225_ScheduleMixin_get_object.py::test_schedule_mixin_get_object_returns_none_without_version_or_current`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
