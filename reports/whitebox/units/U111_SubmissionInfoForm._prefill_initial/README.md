# U111 · `SubmissionInfoForm._prefill_initial`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/interfaces/forms/submission.py`](../../../../src/pretalx/submission/interfaces/forms/submission.py) dòng 78–94 |
| Độ phức tạp Radon (CC) | 10 |
| CFG | N = 8 nút, E = 10 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 10 − 8 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 1 |
| File test | [`test_U111_SubmissionInfoForm__prefill_initial.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U111_SubmissionInfoForm__prefill_initial.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
78      def _prefill_initial(self, initial, *, instance):
79          """Fill in defaults for fields whose value is otherwise ambiguous
80          for a fresh proposal: the submission type, track, and content
81          locale. Mutates ``initial`` in place."""
82          if not instance or not instance.submission_type:
83              access_code_type = (
84                  self.access_code.submission_types.first() if self.access_code else None
85              )
86              initial["submission_type"] = (
87                  access_code_type
88                  or initial.get("submission_type")
89                  or self.event.cfp.default_type
90              )
91          if not instance and self.access_code:
92              initial["track"] = self.access_code.tracks.first()
93          if not instance or not instance.content_locale:
94              initial["content_locale"] = self.event.locale
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L82: if not instance or not instance.submission_type"}
  B2["L83–86: access_code_type = ( … initial[#quot;submission_type…"]
  B3{"L91: if not instance and self.access_code"}
  B4["L92: initial[#quot;track#quot;] = self.access_code.tracks.first()"]
  B5{"L93: if not instance or not instance.content_locale"}
  B6["L94: initial[#quot;content_locale#quot;] = self.event.locale"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 -- Đúng --> B6
  B5 -- Sai --> EXIT
  B6 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L82→L83 (Đúng) | U111-WB-01 |
| 2 | L82→L91 (Sai) | U111-WB-01 |
| 3 | L91→L92 (Đúng) | U111-WB-01 |
| 4 | L91→L93 (Sai) | U111-WB-01 |
| 5 | L93→L94 (Đúng) | U111-WB-01 |
| 6 | L93→thoát hàm (Sai) | U111-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U111-WB-01 | Kịch bản dựng trong test: submission info form prefill initial branches | assert initial_new == { "submission_type": "code-type", "track": "code-track", "content_locale": "de", }; assert initial_existing == { "submission_type": "initial-type", "content_locale": "de", }; assert initial_filled == {"submission_type": "keep", "content_locale": "fr"} | L82→L83 (Đúng); L82→L91 (Sai); L91→L92 (Đúng); L91→L93 (Sai); L93→L94 (Đúng); L93→thoát hàm (Sai) | Pass |

Test tương ứng (pytest node id):

- U111-WB-01: `Unit/bo_test_c2/test_U111_SubmissionInfoForm__prefill_initial.py::test_submission_info_form_prefill_initial_branches`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
