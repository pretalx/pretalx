# V2-131 · `V1SubmitterAccessCodeSerializer.to_representation` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/serializers/access_code.py` (dòng 97–120)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_131_V1SubmitterAccessCodeSerializer_to_representation.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `instance.tracks` (phần tử đầu tiên `track`) | P1: có `track`; P2: rỗng (`None`) | Không áp dụng | không có biên số – chỉ phân hoạch |
| `instance.submission_types` (phần tử đầu tiên `submission_type`) | P1: có `submission_type`; P2: rỗng (`None`) | Không áp dụng | không có biên số – chỉ phân hoạch |
| `self.context.get("request")` & tham số `expand` | P1: `request` là `None`; P2: `request` không expand trường nào; P3: `request` có `expand=track`; P4: `request` có `expand=submission_type`; P5: `request` có `expand=track,submission_type` | Không áp dụng | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-131-BB-01 | `track`: P2 (`None`); `submission_type`: P2 (`None`); `request`: P1 (`None`) | `tracks` rỗng, `submission_types` rỗng, `context={}` | `serializer.to_representation(instance)` | `data["track"] is None` và `data["submission_type"] is None` | Đúng như kết quả mong đợi | Pass |
| V2-131-BB-02 | `track`: P1; `submission_type`: P1; `request`: P2 (không expand) | `track.pk=10`, `submission_type.pk=20`, `request.query_params={}` | `serializer.to_representation(instance)` | `data["track"] == 10` và `data["submission_type"] == 20` | Đúng như kết quả mong đợi | Pass |
| V2-131-BB-03 | `track`: P1; `submission_type`: P1; `request`: P3 (`expand=track`) | `track.pk=10`, `submission_type.pk=20`, `expand="track"` | `serializer.to_representation(instance)` | `data["track"]` là dict serialize từ `_track_serializer`; `data["submission_type"] == 20` | Đúng như kết quả mong đợi | Pass |
| V2-131-BB-04 | `track`: P1; `submission_type`: P1; `request`: P4 (`expand=submission_type`) | `track.pk=10`, `submission_type.pk=20`, `expand="submission_type"` | `serializer.to_representation(instance)` | `data["track"] == 10`; `data["submission_type"]` là dict serialize từ `_submission_type_serializer` | Đúng như kết quả mong đợi | Pass |
| V2-131-BB-05 | `track`: P1; `submission_type`: P1; `request`: P5 (`expand=track,submission_type`) | `track.pk=10`, `submission_type.pk=20`, `expand="track,submission_type"` | `serializer.to_representation(instance)` | Cả `data["track"]` và `data["submission_type"]` đều được serialize đầy đủ | Đúng như kết quả mong đợi | Pass |
| V2-131-BB-06 | `track`: P2 (`None`); `submission_type`: P2 (`None`); `request`: P5 (`expand=track,submission_type`) | `tracks` rỗng, `submission_types` rỗng, `expand="track,submission_type"` | `serializer.to_representation(instance)` | `data["track"] is None` và `data["submission_type"] is None` (không gọi serializer con) | Đúng như kết quả mong đợi | Pass |
