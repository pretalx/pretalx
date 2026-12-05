# U397 · `SubmissionType.default_duration_display`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/models/type.py`](../../../../src/pretalx/submission/models/type.py) dòng 87–91 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U397_SubmissionType_default_duration_display.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U397_SubmissionType_default_duration_display.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
86      @property
87      def default_duration_display(self) -> str:
88          if not self.default_duration:
89              return ""
90          label = capfirst(self._meta.get_field("default_duration").verbose_name)
91          return f"{label}: {humanize_duration(self.default_duration)}"
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L88: if not self.default_duration"}
  B2["L89: return #quot;#quot;"]
  B3["L90–91: label = capfirst(self._meta.g… … return f#quot;{label}: {human…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L88→L89 (Đúng) | U397-WB-01 |
| 2 | L88→L90 (Sai) | U397-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U397-WB-01 | Kịch bản dựng trong test: submission type default duration display empty when zero | assert sub_type.default_duration_display == "" | L88→L89 (Đúng) | Pass |
| U397-WB-02 | Kịch bản dựng trong test: submission type default duration display formats duration | assert result.endswith(humanize_duration(30)); assert ":" in result | L88→L90 (Sai) | Pass |

Test tương ứng (pytest node id):

- U397-WB-01: `Unit/bo_test_c2/test_U397_SubmissionType_default_duration_display.py::test_submission_type_default_duration_display_empty_when_zero`
- U397-WB-02: `Unit/bo_test_c2/test_U397_SubmissionType_default_duration_display.py::test_submission_type_default_duration_display_formats_duration`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
