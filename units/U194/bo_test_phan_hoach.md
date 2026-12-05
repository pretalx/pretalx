# U194 · `update_review_phase` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/domain/review.py` (dòng 94–112)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U194_update_review_phase.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| event.active_review_phase | P1: None; P2: có, now trong cửa sổ; P3: có, now ngoài cửa sổ | - | không có biên số – chỉ phân hoạch |
| Input [event] → phase.start | P1: None; P2: <= now | P3: > now | now=T: start=T-1s, T, T+1s |
| Input [event] → phase.end | P1: None; P2: >= now | P3: < now | now=T: end=T-1s, T, T+1s |
| Input [event] → phase kế tiếp trong review_phases | P1: có phase khớp; P2: không có | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U194-BB-01 | active_review_phase: P2; phase.start: P2; phase.end: P2 | mock now=2026-05-10 12:00; phase A active start=05-01, end=05-20 | event | Trả về A; không đổi DB | Đúng như kết quả mong đợi | Pass |
| U194-BB-02 | active_review_phase: P1; phase.start: P1; phase.end: P1; phase kế tiếp: P1 | phase C start=None end=None, không active | event | activate C; trả về C | Đúng như kết quả mong đợi | Pass |
| U194-BB-03 | active_review_phase: P3; phase kế tiếp: P2 | A active end đã qua; không phase khác khớp | event | A.is_active=False; trả về None | Đúng như kết quả mong đợi | Pass |
| U194-BB-04 | phase.start: P3 | không phase nào active; B start=now+1 ngày, end=None | event | Không activate B; trả về None; DB không đổi | Đúng như kết quả mong đợi | Pass |
| U194-BB-05 | phase.end: P3 | không phase nào active; B start=now-2 ngày, end=now-1 ngày | event | Không activate B; trả về None; DB không đổi | Đúng như kết quả mong đợi | Pass |
