# U304 · `redeem_access_code` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/domain/access_code.py` (dòng 24–36)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U304_redeem_access_code.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [access_code] → locked (bản ghi access code khóa select_for_update) | P1: tồn tại trong DB | P2: None (đã bị xóa) | không có biên số – chỉ phân hoạch |
| maximum_uses | P1: None/0 (không giới hạn); P2: số nguyên >=1 | - | maximum_uses=1 với redeemed: 0 (min-1 của redeemed=max), 1 (=max) |
| redeemed (so với maximum_uses) | P1: redeemed < maximum_uses | P2: redeemed >= maximum_uses | maximum_uses=5: redeemed=3,4 (max-1),5 (max),6 (max+1) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U304-BB-01 | locked: P1; maximum_uses: P2; redeemed: P1 | SubmitterAccessCode maximum_uses=5, redeemed=3 (bản ghi còn trong DB) | access_code=<code đó> | Không exception; DB redeemed=4; access_code.redeemed=4 sau refresh_from_db (tăng nguyên tử bằng F()) | Đúng như kết quả mong đợi | Pass |
| U304-BB-02 | locked: P1; maximum_uses: P1 | SubmitterAccessCode maximum_uses=None, redeemed=7 | access_code=<code đó> | Không exception (không giới hạn lượt); DB redeemed=8; access_code.redeemed=8 sau refresh_from_db | Đúng như kết quả mong đợi | Pass |
| U304-BB-03 | locked: P2 | access_code object có pk nhưng bản ghi đã bị xóa khỏi DB | access_code=<object đã xóa> | Raise SubmissionError('This access code can no longer be used.'); không update | Đúng như kết quả mong đợi | Pass |
| U304-BB-04 | redeemed: P2 | SubmitterAccessCode maximum_uses=1, redeemed=3 (đã vượt lượt) | access_code=<code đó> | Raise SubmissionError('This access code can no longer be used.'); redeemed vẫn 3 | Đúng như kết quả mong đợi | Pass |
