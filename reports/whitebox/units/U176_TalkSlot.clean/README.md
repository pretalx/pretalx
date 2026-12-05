# U176 · `TalkSlot.clean`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/schedule/models/slot.py`](../../../../src/pretalx/schedule/models/slot.py) dòng 138–154 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 12 nút, E = 14 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 14 − 12 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 2 |
| File test | [`test_schedule_models_slot_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_schedule_models_slot_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
138      def clean(self):
139          super().clean()
140          event = self.event
141          errors = {}
142          for field in ("start", "end"):
143              try:
144                  validate_slot_within_event(getattr(self, field), event=event)
145              except ValidationError as exc:
146                  errors[field] = exc.messages
147          try:
148              validate_slot_time_range(start=self.start, end=self.end)
149          except ValidationError as exc:
150              errors.setdefault("end", []).extend(exc.messages)
151          if self.room_id and self.room.hidden:
152              errors["room"] = [ROOM_HIDDEN_ERROR]
153          if errors:
154              raise ValidationError(errors)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L139–141: super().clean() … errors = {}"]
  B2{"L142: for field in ('start', 'end')"}
  B3["L143–144: try: … validate_slot_within_event(ge…"]
  B4["L145–146: except ValidationError as exc: … errors[field] = exc.messages"]
  B5["L147–148: try: … validate_slot_time_range(star…"]
  B6["L149–150: except ValidationError as exc: … errors.setdefault(#quot;end#q…"]
  B7{"L151: if self.room_id and self.room.hidden"}
  B8["L152: errors[#quot;room#quot;] = [ROOM_HIDDEN_ERROR]"]
  B9{"L153: if errors"}
  B10["L154: raise ValidationError(errors)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B5
  B3 --> B2
  B4 --> B2
  B5 --> B7
  B6 --> B7
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B9
  B9 -- Đúng --> B10
  B9 -- Sai --> EXIT
  B10 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L142→L143 (lặp) | U176-WB-01, U176-WB-02 |
| 2 | L142→L147 (thoát vòng lặp) | U176-WB-01, U176-WB-02 |
| 3 | L151→L152 (Đúng) | U176-WB-01 |
| 4 | L151→L153 (Sai) | U176-WB-02 |
| 5 | L153→L154 (Đúng) | U176-WB-01 |
| 6 | L153→thoát hàm (Sai) | U176-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U176-WB-01 | Kịch bản dựng trong test: talk slot clean collects all validation errors | assert exc_info.value.message_dict == { "start": ["bad s"], "end": ["bad e", "bad range"], "room": [slot_module.ROOM_HIDDEN_ERROR], }; ném ValidationError | L142→L143 (lặp); L142→L147 (thoát vòng lặp); L151→L152 (Đúng); L153→L154 (Đúng) | Pass |
| U176-WB-02 | Kịch bản dựng trong test: talk slot clean valid with visible room | Không ném ngoại lệ (test không có assert: chạy hết là đạt) | L142→L143 (lặp); L142→L147 (thoát vòng lặp); L151→L153 (Sai); L153→thoát hàm (Sai) | Pass |

Test tương ứng (pytest node id):

- U176-WB-01: `Unit/whitebox/test_schedule_models_slot_units.py::test_talk_slot_clean_collects_all_validation_errors`
- U176-WB-02: `Unit/whitebox/test_schedule_models_slot_units.py::test_talk_slot_clean_valid_with_visible_room`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
