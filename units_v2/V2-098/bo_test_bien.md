# V2-098 · `Submission.signup_status` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 731–741)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_098_Submission_signup_status.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.effective_signup_capacity``, ``self.confirmed_signup_count``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``self._annotated_signup_status``, ``self.event.get_feature_flag("attendee_signup")``, ``self.requires_signup``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.effective_signup_capacity`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `capacity = 0` và `capacity = 10` | Xét biên mạnh (OFAT) |
| ``self.confirmed_signup_count`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | với `capacity = 10`: `9` (`capacity-1`), `10` (`capacity`), `11` (`capacity+1`); với `capacity = 0`: `0`, `1` | Xét biên mạnh (OFAT) |
| ``self._annotated_signup_status`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``self.event.get_feature_flag("attendee_signup")`` | datetime (YYYY-MM-DD HH:MM:SS) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``self.requires_signup`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-098-BB-08 | Cận biên | `confirmed_signup_count == capacity - 1` (`9`, `capacity=10`, P1) | `attendee_signup=True`, `requires_signup=True`, `effective_signup_capacity=10` | `confirmed_signup_count=9` | `SignupStatus.OPEN` | Đúng như kết quả mong đợi | Pass |
| V2-098-BB-09 | Biên | `confirmed_signup_count == capacity` (`10`, `capacity=10`, P2) | `attendee_signup=True`, `requires_signup=True`, `effective_signup_capacity=10` | `confirmed_signup_count=10` | `SignupStatus.FULL` | Đúng như kết quả mong đợi | Pass |
| V2-098-BB-10 | Cận biên | `confirmed_signup_count == capacity + 1` (`11`, `capacity=10`, P2) | `attendee_signup=True`, `requires_signup=True`, `effective_signup_capacity=10` | `confirmed_signup_count=11` | `SignupStatus.FULL` | Đúng như kết quả mong đợi | Pass |
| V2-098-BB-11 | Biên | `capacity == 0`, `confirmed_signup_count == 0` (biên 0, P2) | `attendee_signup=True`, `requires_signup=True`, `effective_signup_capacity=0` | `confirmed_signup_count=0` | `SignupStatus.FULL` | Đúng như kết quả mong đợi | Pass |
| V2-098-BB-12 | Cận biên | `capacity == 0`, `confirmed_signup_count == 1` (`0 + 1`, P2) | `attendee_signup=True`, `requires_signup=True`, `effective_signup_capacity=0` | `confirmed_signup_count=1` | `SignupStatus.FULL` | Đúng như kết quả mong đợi | Pass |
