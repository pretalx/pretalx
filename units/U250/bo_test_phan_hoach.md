# U250 · `Anonymise.form_valid` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 888–897)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U250_Anonymise_form_valid.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.object.is_anonymised (trước khi lưu) | A1: False; A2: True | - | không có biên số – chỉ phân hoạch |
| POST['action'] | N1: 'next'; N2: thiếu/'save'/khác | - | không có biên số – chỉ phân hoạch |
| next_unanonymised (submission anonymised IS NULL đầu tiên) | X1: tồn tại; X0: None | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U250-BB-01 | is_anonymised: A1; POST['action']: N1; next_unanonymised: X1 | user orga quyền orga_update_submission; submission ABC chưa anonymised (anonymised=None); submission DEF anonymised=None | POST action=next | Lưu ABC.anonymised; message success 'This proposal is now marked as anonymised.'; 302 tới DEF.orga_urls.anonymise | Đúng như kết quả mong đợi | Pass |
| U250-BB-02 | is_anonymised: A2; POST['action']: N2 | user orga quyền orga_update_submission; submission ABC đã anonymised ({'_anonymised': True, ...}); submission DEF anonymised=None | POST action=save | message success 'The anonymisation has been updated.'; 302 tới ABC.orga_urls.anonymise (không chuyển sang DEF) | Đúng như kết quả mong đợi | Pass |
| U250-BB-03 | is_anonymised: A1; POST['action']: N1; next_unanonymised: X0 | user orga quyền orga_update_submission; submission ABC anonymised=None; mọi submission khác đều đã anonymised | POST action=next | message success 'This proposal is now marked as anonymised.'; 302 tới ABC.orga_urls.anonymise | Đúng như kết quả mong đợi | Pass |
| U250-BB-04 | POST['action']: N1; next_unanonymised: X0 (DEF anonymised={} không NULL) | user orga quyền orga_update_submission; submission ABC; DEF.anonymised={} (is_anonymised=False) | POST action=next | Mong đợi chuyển tới DEF (chưa anonymised). Thực tế filter anonymised__isnull=True bỏ qua DEF → 302 về ABC [NGHI LỖI: tiêu chí 'chưa anonymised' của next_unanonymised khác is_anonymised] | XFAIL (NGHI LỖI: next_unanonymised lọc anonymised__isnull khác is_anonymised) | XFAIL |
