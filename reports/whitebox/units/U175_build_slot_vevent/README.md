# U175 · `build_slot_vevent`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 12/12 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/schedule/domain/ical.py`](../../../../src/pretalx/schedule/domain/ical.py) dòng 25–51 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 4 nút, E = 3 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 3 − 4 + 2) |
| Nhánh C2 | N/A |
| Số test case | 6 |
| File test | [`test_schedule_domain_ical_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_schedule_domain_ical_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
25  def build_slot_vevent(slot, calendar, *, creation_time=None, netloc=None):
26      """Append a VEVENT for *slot* to *calendar*. No-op if the slot is incomplete."""
27      if not slot.start or not slot.local_end or not slot.room or not slot.submission:
28          return
29      import icalendar  # noqa: PLC0415 -- slow import
30  
31      creation_time = creation_time or dt.datetime.now(ZoneInfo("UTC"))
32      netloc = netloc or get_netloc(slot.event)
33  
34      vevent = icalendar.Event()
35      vevent.add(
36          "summary",
37          strip_control_characters(
38              f"{slot.submission.title} - {slot.submission.display_speaker_names}"
39          ),
40      )
41      vevent.add("dtstamp", creation_time)
42      vevent.add("location", strip_control_characters(slot.room.name))
43      vevent.add(
44          "uid",
45          f"pretalx-{slot.submission.event.slug}-{slot.submission.code}{slot.id_suffix}@{netloc}",
46      )
47      vevent.add("dtstart", slot.local_start)
48      vevent.add("dtend", slot.local_end)
49      vevent.add("description", strip_control_characters(slot.submission.abstract))
50      vevent.add("url", slot.submission.urls.public.full())
51      calendar.add_component(vevent)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L27–28: if not slot.start or not slot… … return"]
  B2["L31–51: creation_time = creation_time… … calendar.add_component(vevent)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
  B2 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `slot.start` (L27) | if | Đúng: U175-WB-05, U175-WB-06, U175-WB-04, U175-WB-01, U175-WB-02 | Sai: U175-WB-03 |
| 2 | `slot.local_end` (L27) | if | Đúng: U175-WB-05, U175-WB-06, U175-WB-01, U175-WB-02 | Sai: U175-WB-04 |
| 3 | `slot.room` (L27) | if | Đúng: U175-WB-06, U175-WB-01, U175-WB-02 | Sai: U175-WB-05 |
| 4 | `slot.submission` (L27) | if | Đúng: U175-WB-01, U175-WB-02 | Sai: U175-WB-06 |
| 5 | `creation_time` (L31) | toán hạng or | Đúng: U175-WB-02 | Sai: U175-WB-01 |
| 6 | `netloc` (L32) | toán hạng or | Đúng: U175-WB-02 | Sai: U175-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U175-WB-01 | Kịch bản dựng trong test: uses defaults and adds event | assert len(cal.subcomponents) == 1; assert str(vevent["summary"]) == "Keynote - Ada Lovelace"; assert str(vevent["location"]) == "Main Hall"; … (+4 assert) | slot.start = Đúng; slot.local_end = Đúng; slot.room = Đúng; slot.submission = Đúng; creation_time = Sai; netloc = Sai | Pass |
| U175-WB-02 | Kịch bản dựng trong test: uses explicit creation time and netloc | assert vevent["dtstamp"].dt == created; assert str(vevent["uid"]) == "pretalx-conf-XYZ@custom.example" | slot.start = Đúng; slot.local_end = Đúng; slot.room = Đúng; slot.submission = Đúng; creation_time = Đúng; netloc = Đúng | Pass |
| U175-WB-03 | overrides={'start': None} | assert len(cal.subcomponents) == 0 | slot.start = Sai | Pass |
| U175-WB-04 | overrides={'local_end': None} | assert len(cal.subcomponents) == 0 | slot.start = Đúng; slot.local_end = Sai | Pass |
| U175-WB-05 | overrides={'room': None} | assert len(cal.subcomponents) == 0 | slot.start = Đúng; slot.local_end = Đúng; slot.room = Sai | Pass |
| U175-WB-06 | overrides={'submission': None} | assert len(cal.subcomponents) == 0 | slot.start = Đúng; slot.local_end = Đúng; slot.room = Đúng; slot.submission = Sai | Pass |

Test tương ứng (pytest node id):

- U175-WB-01: `Unit/whitebox/test_schedule_domain_ical_units.py::test_build_slot_vevent_uses_defaults_and_adds_event`
- U175-WB-02: `Unit/whitebox/test_schedule_domain_ical_units.py::test_build_slot_vevent_uses_explicit_creation_time_and_netloc`
- U175-WB-03: `Unit/whitebox/test_schedule_domain_ical_units.py::test_build_slot_vevent_skips_incomplete_slot[overrides0]`
- U175-WB-04: `Unit/whitebox/test_schedule_domain_ical_units.py::test_build_slot_vevent_skips_incomplete_slot[overrides1]`
- U175-WB-05: `Unit/whitebox/test_schedule_domain_ical_units.py::test_build_slot_vevent_skips_incomplete_slot[overrides2]`
- U175-WB-06: `Unit/whitebox/test_schedule_domain_ical_units.py::test_build_slot_vevent_skips_incomplete_slot[overrides3]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
