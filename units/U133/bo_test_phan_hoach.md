# U133 · `_remap_filter` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/receivers.py` (dòng 65–83)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U133_remap_filter.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| param | P1: 'track'; P2: 'submission_type'; P3: 'tags'; P4: 'question_<pk>'; P5: tham số khác → giữ nguyên | P6: 'question_<không số>' hoặc 'question_' → (None, []) | không có biên số – chỉ phân hoạch |
| question_map (P4) | P1: có pk → param mới | P2: không có pk → (None, []) | không có biên số – chỉ phân hoạch |
| option_map[pk] | P1: dict khác rỗng → remap giá trị số; P2: None/{} → giữ values | - | không có biên số – chỉ phân hoạch |
| values | P1: list giá trị (int/str) → chuyển str | - | số phần tử: 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U133-BB-01 | param: P1; values: P1 | track_map={1: Track(pk=11)}, các map khác {} | _remap_filter('track', [1,2], ...) | Trả về ('track', ['11']) (2 không có trong map bị bỏ) | Đúng như kết quả mong đợi | Pass |
| U133-BB-02 | param: P2; values: P1 | submission_type_map={4: Type(pk=40)} | _remap_filter('submission_type', ['4'], ...) | Trả về ('submission_type', ['40']) | Đúng như kết quả mong đợi | Pass |
| U133-BB-03 | param: P3; values: P1 | tag_map={7: Tag(pk=70)} | _remap_filter('tags', [7], ...) | Trả về ('tags', ['70']) | Đúng như kết quả mong đợi | Pass |
| U133-BB-04 | param: P4; question_map (P4): P1; option_map[pk]: P1; values: P1 | question_map={5: Q(pk=50)}, option_map={5:{7: Opt(pk=70)}} | _remap_filter('question_5', ['7','9','yes'], ...) | Trả về ('question_50', ['70','yes']) ('9' không có trong map bị bỏ) | Đúng như kết quả mong đợi | Pass |
| U133-BB-05 | param: P4; question_map (P4): P1; option_map[pk]: P2; values: P1 | question_map={5: Q(pk=50)}, option_map={} | _remap_filter('question_5', [1,'yes'], ...) | Trả về ('question_50', ['1','yes']) | Đúng như kết quả mong đợi | Pass |
| U133-BB-06 | param: P5; values: P1 | - | _remap_filter('state', ['accepted'], ...) | Trả về ('state', ['accepted']) | Đúng như kết quả mong đợi | Pass |
| U133-BB-07 | param: P6 | question_map={5: Q(pk=50)} | _remap_filter('question_abc', ['x'], ...); _remap_filter('question_', ['x'], ...) | Trả về (None, []) cho cả hai | Đúng như kết quả mong đợi | Pass |
| U133-BB-08 | param: P4; question_map (P4): P2 | question_map={} | _remap_filter('question_5', ['x'], ...) | Trả về (None, []) | Đúng như kết quả mong đợi | Pass |
