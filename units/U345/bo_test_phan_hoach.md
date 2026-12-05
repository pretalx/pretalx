# U345 · `CRUDView.get_back_button` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/generic.py` (dòng 540–541)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U345_CRUDView_get_back_button.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.next_url | P1: có URL hợp lệ; P2: None | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U345-BB-01 | self.next_url: P1 | - | GET ?next=/orga/event/democon/talks/ | Trả LinkButton href='/orga/event/democon/talks/', label=phrases.base.back_button, color='secondary', icon=None | Đúng như kết quả mong đợi | Pass |
| U345-BB-02 | self.next_url: P2 | url_name='speaker', namespace='orga' | GET không next (hoặc next=https://evil.com) | Trả LinkButton href=reverse('orga:speaker.list') | Đúng như kết quả mong đợi | Pass |
