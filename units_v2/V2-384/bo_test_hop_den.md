# Kiểm thử Hộp đen hợp nhất — V2-384 (`ReviewScoreCategoryForm.get_label_fields`)

- **File nguồn:** `src/pretalx/submission/interfaces/forms/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_384_ReviewScoreCategoryForm_get_label_fields.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Self.label_fields | float / Decimal (2 chữ số thập phân) (ε = 0.01) | mức bình thường giữa vùng hợp lệ | độ dài `self.label_fields`: 0 (biên dưới), 1 (cận biên), 2 (nhiều phần tử) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Trường self[f"value_{id}"], self[f"label_{id}"].

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.label_fields | P1: rỗng []; P2: có >= 1 phần tử {"score": obj(id=...)} | — |
| Trường self[f"value_{id}"], self[f"label_{id}"] | P1: tồn tại đủ cả hai khóa cho mọi score_id | P2: thiếu khóa value_{id} hoặc label_{id} -> KeyError |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-384-BB-01` | Phân hoạch | self.label_fields: P1 | self.label_fields = [] | list(ReviewScoreCategoryForm.get_label_fields(fake_self)) | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-384-BB-02` | Phân hoạch | self.label_fields: P2; trường: P1 | label_fields có 2 score (id=10, id=20), self có đủ value_10/label_10/value_20/label_20 | list(ReviewScoreCategoryForm.get_label_fields(fake_self)) | [(v10, l10), (v20, l20)] | Đúng như kết quả mong đợi | **Pass** |
| `V2-384-BB-03` | Phân hoạch | self.label_fields: P2; trường: P2 | label_fields có score id=99, self thiếu "label_99" | list(ReviewScoreCategoryForm.get_label_fields(fake_self)) | Ném KeyError | Đúng như kết quả mong đợi | **Pass** |
| `V2-384-BB-04` | Biên | len(self.label_fields) = 0 (biên dưới vòng lặp) | fields = {} | self.label_fields = [] | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-384-BB-05` | Cận biên | len(self.label_fields) = 1 (min + 1) | fields = {"value_1": "v1", "label_1": "l1"} | self.label_fields = [{"score": obj(id=1)}] | [("v1", "l1")] | Đúng như kết quả mong đợi | **Pass** |
| `V2-384-BB-06` | Cận biên | len(self.label_fields) = 2 (min + 2) | fields có đủ cặp cho id=1 và id=2 | self.label_fields gồm 2 phần tử id=1, id=2 | [("v1", "l1"), ("v2", "l2")] | Đúng như kết quả mong đợi | **Pass** |
