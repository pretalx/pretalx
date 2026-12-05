# V2-091 · `User.get_speaker` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/person/models/user.py` (dòng 207–236)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_091_User_get_speaker.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-091-BB-07 | Cận biên | `len(self._speakers) == 0` (`1 - 1`, P4) | `self._speakers=[]`, `profiles` trả về `db_spk` | `User.get_speaker(self, event(pk=10))` | Bỏ qua `_speakers`, truy vấn `self.profiles` và trả về `db_spk` | Đúng như kết quả mong đợi | Pass |
| V2-091-BB-08 | Biên | `len(self._speakers) == 1` (biên đúng `== 1`, P2) | `self._speakers=[prefetched(event_id=10)]` | `User.get_speaker(self, event(pk=10))` | Dùng trực tiếp `prefetched`, lưu vào `speaker_cache[10]`, không truy vấn `self.profiles` | Đúng như kết quả mong đợi | Pass |
| V2-091-BB-09 | Cận biên | `len(self._speakers) == 2` (`1 + 1`, P4) | `self._speakers=[spk1(event_id=10), spk2(event_id=11)]`, `profiles` trả về `db_spk` | `User.get_speaker(self, event(pk=10))` | Bỏ qua `_speakers` do `len != 1`, truy vấn `self.profiles` và trả về `db_spk` | Đúng như kết quả mong đợi | Pass |
