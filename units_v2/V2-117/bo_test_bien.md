# U166 · `ReviewAssignmentForm.__init__` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/forms/review.py` (dòng 36–70)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U166_ReviewAssignmentForm___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `reviewers`, `đội reviewer của event`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `review_mapping`, `submissions`, `event`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `reviewers` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử queryset: 0, 1, nhiều (phân biệt 'is not None') | Xét biên mạnh (OFAT) |
| `đội reviewer của event` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số team: 0, 1, 2 (trùng track) | Xét biên mạnh (OFAT) |
| `review_mapping` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `submissions` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `event` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U166-BB-05 | Biên | reviewers: 0 phần tử (P2) | event có 2 reviewer | ReviewAssignmentForm(event=demo, reviewers=User.objects.none()) | form.reviewers rỗng (không fallback về event.reviewers vì không phải None) | Đúng như kết quả mong đợi | Pass |
| U166-BB-06 | Cận biên | reviewers: 1 phần tử | event có 2 reviewer u1,u2 | ReviewAssignmentForm(event=demo, reviewers=User.objects.filter(pk=u1.pk)) | list(form.reviewers)==[u1] | Đúng như kết quả mong đợi | Pass |
| U166-BB-07 | Cận biên | số team: 2 trùng track | team A {u1} limit Track1; team B {u2} limit Track1 | ReviewAssignmentForm(event=demo) | reviewers_by_track[Track1]=={u1,u2} (hợp tập) | Đúng như kết quả mong đợi | Pass |
