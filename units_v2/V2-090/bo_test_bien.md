# V2-090 · `shred_speaker_profile` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/person/domain/profile.py` (dòng 124–146)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_090_shred_speaker_profile.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``profile.answers``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``profile.is_managed``, ``profile.submissions.exists()``, ``profile.profile_picture``, ``user``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``profile.answers`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử `answers`: 0 (Biên), 1 (Cận biên), 2 (Cận biên) | Xét biên mạnh (OFAT) |
| ``profile.is_managed`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``profile.submissions.exists()`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``profile.profile_picture`` | date (YYYY-MM-DD) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``user`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-090-BB-05 | Biên | `len(profile.answers) == 0` (vòng lặp 0 lần) | `is_managed=True`, `submissions.exists()=False`, `answers=[]` | `shred_speaker_profile(profile)` | Vòng lặp không chạy lần nào, xóa profile và ghi log thành công | Đúng như kết quả mong đợi | Pass |
| V2-090-BB-06 | Cận biên | `len(profile.answers) == 1` (0 + 1, vòng lặp 1 lần) | `is_managed=True`, `submissions.exists()=False`, `answers=[ans1]` | `shred_speaker_profile(profile)` | Gọi `ans1.delete()` đúng 1 lần, xóa profile và ghi log thành công | Đúng như kết quả mong đợi | Pass |
| V2-090-BB-07 | Cận biên | `len(profile.answers) == 2` (1 + 1, vòng lặp 2 lần) | `is_managed=True`, `submissions.exists()=False`, `answers=[ans1, ans2]` | `shred_speaker_profile(profile)` | Gọi `delete()` đúng 1 lần trên mỗi phần tử `ans1`, `ans2`, xóa profile và ghi log thành công | Đúng như kết quả mong đợi | Pass |
