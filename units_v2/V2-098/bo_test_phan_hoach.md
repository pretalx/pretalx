# V2-098 · `Submission.signup_status` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 731–741)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_098_Submission_signup_status.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.effective_signup_capacity``, ``self.confirmed_signup_count``, ``self._annotated_signup_status``, ``self.event.get_feature_flag("attendee_signup")``, ``self.requires_signup``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self.effective_signup_capacity``, ``self.confirmed_signup_count``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self._annotated_signup_status` | P1: có thuộc tính `_annotated_signup_status` (trả về trực tiếp, kể cả `None`); P2: không có thuộc tính | — | không có biên số – chỉ phân hoạch |
| `self.event.get_feature_flag("attendee_signup")` | P1: `True`; P2: `False` → `None` | — | không có biên số – bool |
| `self.requires_signup` | P1: `True`; P2: `False` → `None` | — | không có biên số – bool |
| `self.effective_signup_capacity` | P1: `None` (không giới hạn → `OPEN`); P2: số nguyên `>= 0` | — | `capacity = 0` và `capacity = 10` |
| `self.confirmed_signup_count` | P1: `< capacity` → `OPEN`; P2: `>= capacity` → `FULL` | — | với `capacity = 10`: `9` (`capacity-1`), `10` (`capacity`), `11` (`capacity+1`); với `capacity = 0`: `0`, `1` |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-098-BB-01 | `_annotated_signup_status`: P1 (có giá trị `FULL`) | `self._annotated_signup_status=SignupStatus.FULL` | `Submission.signup_status.func(self)` | `SignupStatus.FULL`, không gọi `get_feature_flag` | Đúng như kết quả mong đợi | Pass |
| V2-098-BB-02 | `_annotated_signup_status`: P1 (có giá trị `None`) | `self._annotated_signup_status=None` | `Submission.signup_status.func(self)` | `None`, không gọi `get_feature_flag` | Đúng như kết quả mong đợi | Pass |
| V2-098-BB-03 | `_annotated_signup_status`: P2; `attendee_signup`: P2 (`False`) | `get_feature_flag("attendee_signup")=False` | `Submission.signup_status.func(self)` | `None` | Đúng như kết quả mong đợi | Pass |
| V2-098-BB-04 | `_annotated_signup_status`: P2; `attendee_signup`: P1; `requires_signup`: P2 (`False`) | `attendee_signup=True`, `requires_signup=False` | `Submission.signup_status.func(self)` | `None` | Đúng như kết quả mong đợi | Pass |
| V2-098-BB-05 | `attendee_signup`: P1; `requires_signup`: P1; `capacity`: P1 (`None`) | `effective_signup_capacity=None`, `confirmed_signup_count=50` | `Submission.signup_status.func(self)` | `SignupStatus.OPEN` | Đúng như kết quả mong đợi | Pass |
| V2-098-BB-06 | `capacity`: P2 (`20`); `confirmed_signup_count`: P1 (`5 < 20`) | `effective_signup_capacity=20`, `confirmed_signup_count=5` | `Submission.signup_status.func(self)` | `SignupStatus.OPEN` | Đúng như kết quả mong đợi | Pass |
| V2-098-BB-07 | `capacity`: P2 (`20`); `confirmed_signup_count`: P2 (`25 >= 20`) | `effective_signup_capacity=20`, `confirmed_signup_count=25` | `Submission.signup_status.func(self)` | `SignupStatus.FULL` | Đúng như kết quả mong đợi | Pass |
