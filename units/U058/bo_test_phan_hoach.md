# U058 · `apply_uploaded_options` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/domain/question.py` (dòng 42–90)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U058_apply_uploaded_options.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| options | P2: list >=1 phần tử (str hoặc LazyI18nString) | P1: None / [] | số phần tử: 0, 1, 2, nhiều |
| replace | P1: True (xóa answers + options rồi tạo lại); P2: False (merge) | - | không có biên số – chỉ phân hoạch |
| kiểu options[0] & event.is_multilingual | P1: LazyI18nString & multilingual (i18n); P2: str hoặc monolingual (chuẩn hóa về str) | - | không có biên số – chỉ phân hoạch |
| option so với existing | P1: mới (chưa có); P2: đã có cùng vị trí; P3: đã có khác vị trí | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U058-BB-01 | options: P2; replace: P2; kiểu: P2; option so với existing: P1 | event monolingual; question có A(pos1) | options=['B'], replace=False | Tạo B position=1 với identifier duy nhất; A giữ nguyên (không xóa); không xóa answer | Đúng như kết quả mong đợi | Pass |
| U058-BB-02 | options: P2; replace: P2; kiểu: P1; option so với existing: P2 | event multilingual (en,de); existing option answer={'en':'Yes','de':'Ja'} position=1 | options=[LazyI18nString({'en':'Yes','de':'Ja'})], replace=False | Khớp key str() theo ngôn ngữ hiện hành; không tạo mới, không cập nhật position | Đúng như kết quả mong đợi | Pass |
| U058-BB-03 | options: P2; replace: P2; kiểu: P2; option so với existing: P3 | existing A(pos1), B(pos2) | options=['B','A'], replace=False | Không tạo mới; bulk_update: B.position=1, A.position=2 | Đúng như kết quả mong đợi | Pass |
| U058-BB-04 | options: P2; replace: P1 | question có options A,B và 3 answers | options=['X','Y'], replace=True | Tất cả answers & options cũ bị xóa; tạo X(position=1), Y(position=2) | Đúng như kết quả mong đợi | Pass |
| U058-BB-05 | options: P2; replace: P2; kiểu: P2; option so với existing: P1 | question không option | options=['A','A'], replace=False | Tạo 2 option 'A' (pos1,pos2) vì không khử trùng trong input [NGHI LỖI: option trùng lặp được tạo 2 lần] | Đúng như kết quả mong đợi | Pass |
| U058-BB-06 | options: P1 | question có 2 options, 1 answer | options=[], replace=True | Return None; không thay đổi DB (options và answers giữ nguyên) | Đúng như kết quả mong đợi | Pass |
