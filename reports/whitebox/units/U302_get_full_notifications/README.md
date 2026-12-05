# U302 · `get_full_notifications`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/schedule/domain/notifications.py`](../../../../src/pretalx/schedule/domain/notifications.py) dòng 37–48 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_schedule_domain_notifications_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_schedule_domain_notifications_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
37  def get_full_notifications(speaker, event):
38      """Builds a notification dict for a speaker, pretending that the current
39      schedule version is the first one. That is, all talks will be included
40      in the create section."""
41      if not event.current_schedule or speaker is None:
42          return {"create": [], "update": []}
43      return {
44          "create": event.current_schedule.scheduled_talks.filter(
45              submission__speakers=speaker
46          ),
47          "update": [],
48      }
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L41: if not event.current_schedule or speaker is None"}
  B2["L42: return {#quot;create#quot;: [], #quot;update#quot;: []}"]
  B3["L43: return {"]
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
| 1 | L41→L42 (Đúng) | U302-WB-02 |
| 2 | L41→L43 (Sai) | U302-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U302-WB-01 | Kịch bản dựng trong test: filters scheduled talks for speaker | assert result == {"create": filtered_talks, "update": []}; assert calls == [{"submission__speakers": speaker}] | L41→L43 (Sai) | Pass |
| U302-WB-02 | current_schedule=None; speaker=namespace(pk=1) | assert get_full_notifications(speaker, event) == {"create": [], "update": []} | L41→L42 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U302-WB-01: `Unit/whitebox/test_schedule_domain_notifications_units.py::test_get_full_notifications_filters_scheduled_talks_for_speaker`
- U302-WB-02: `Unit/whitebox/test_schedule_domain_notifications_units.py::test_get_full_notifications_returns_empty_without_schedule_or_speaker[None-speaker0]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
