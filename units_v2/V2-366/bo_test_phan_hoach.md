# V2-366 · `SpeakerInformationForm.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/interfaces/forms/information.py` (dòng 13–20)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_366_SpeakerInformationForm___init.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `event` | P1: đối tượng `event` hợp lệ (có `submission_types`, `tracks`, `has_active_tracks`) | P2: `event=None` → `AttributeError` | không có biên số – chỉ phân hoạch |
| `event.has_active_tracks` | P1: `True` → giữ `"limit_tracks"` và gán `queryset = event.tracks.all()`; P2: `False` → xóa `"limit_tracks"` khỏi `self.fields` | — (kiểu bool) | `bool` không có biên |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-366-BB-01 | event: P1; event.has_active_tracks: P1 | `super().__init__` được stub khởi tạo `instance` và `fields` (`limit_types`, `limit_tracks`) | `SpeakerInformationForm(event=event_with_tracks)` (`has_active_tracks=True`) | `form.instance.event is event`; `fields["limit_types"].queryset == types_qs`; `fields["limit_tracks"].queryset == tracks_qs` | Đúng như kết quả mong đợi | Pass |
| V2-366-BB-02 | event: P1; event.has_active_tracks: P2 | `super().__init__` được stub khởi tạo `instance` và `fields` (`limit_types`, `limit_tracks`) | `SpeakerInformationForm(event=event_no_tracks)` (`has_active_tracks=False`) | `form.instance.event is event`; `fields["limit_types"].queryset == types_qs`; `"limit_tracks" not in form.fields` | Đúng như kết quả mong đợi | Pass |
| V2-366-BB-03 | event: P2 | `super().__init__` được stub khởi tạo `instance` và `fields` | `SpeakerInformationForm(event=None)` | Ném `AttributeError` | Đúng như kết quả mong đợi | Pass |
