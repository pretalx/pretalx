# U274 · `generate_script_tag` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/templatetags/vite.py` (dòng 27–33)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U274_generate_script_tag.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| settings.VITE_DEV_MODE | P1: True → nối VITE_DEV_SERVER; P2: False → nối STATIC_URL | - | không có biên số – chỉ phân hoạch |
| attrs | P1: rỗng; P2: có thuộc tính | - | số thuộc tính: 0, 1, 2 |
| path | P1: tương đối; P2: tuyệt đối '/...' (urljoin bỏ base path) | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U274-BB-01 | settings.VITE_DEV_MODE: P1; attrs: P1; path: P1 | VITE_DEV_MODE=True, VITE_DEV_SERVER='http://localhost:8080' | path='js/app.js', attrs={} | '<script  src="http://localhost:8080/js/app.js"></script>' (2 khoảng trắng) | Đúng như kết quả mong đợi | Pass |
| U274-BB-02 | settings.VITE_DEV_MODE: P2; attrs: P2; path: P2 | VITE_DEV_MODE=False, STATIC_URL='/static/' | path='/js/app.js', attrs={'type':'module'} | src="/js/app.js" (urljoin thay thế đường dẫn) | Đúng như kết quả mong đợi | Pass |
