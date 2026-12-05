# V2-316 · `SpeakerTable.get_visible_submissions` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/tables/speaker.py` (dòng 323–335)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_316_SpeakerTable_get_visible_submissions.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-316-BB-04 | Cận biên | `len(self.paginated_rows) = 0` (min-1 cho tập chứa `record`) | `record` chưa có `visible_submissions`; `self.paginated_rows = []` | `SpeakerTable.get_visible_submissions(self_gia, record)` | Gọi `prefetch_related_objects` với `[]` và phát sinh `AttributeError` | Đúng như kết quả mong đợi | Pass |
| V2-316-BB-05 | Biên | `len(self.paginated_rows) = 1` (min chứa `record`) | `record` chưa có `visible_submissions`; `self.paginated_rows = [row(record)]` | `SpeakerTable.get_visible_submissions(self_gia, record)` | Prefetch danh sách 1 phần tử `[record]` và trả về `record.visible_submissions` | Đúng như kết quả mong đợi | Pass |
| V2-316-BB-06 | Cận biên | `len(self.paginated_rows) = 2` (min+1) | `record` chưa có `visible_submissions`; `self.paginated_rows = [row(record), row(other)]` | `SpeakerTable.get_visible_submissions(self_gia, record)` | Prefetch danh sách 2 phần tử `[record, other]` và trả về `record.visible_submissions` | Đúng như kết quả mong đợi | Pass |
