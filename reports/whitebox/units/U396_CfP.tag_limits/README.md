# U396 · `CfP.tag_limits`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/models/cfp.py`](../../../../src/pretalx/submission/models/cfp.py) dòng 208–210 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_submission_models_cfp_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_models_cfp_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
207      @property
208      def tag_limits(self) -> tuple[int | None, int | None]:
209          field = self.fields.get("tags") or default_fields()["tags"]
210          return field.get("min"), field.get("max")
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L209–210: field = self.fields.get(#quot… … return field.get(#quot;min#qu…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `self.fields.get("tags")` (L209) | toán hạng or | Đúng: U396-WB-02 | Sai: U396-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U396-WB-01 | Kịch bản dựng trong test: falls back to default fields | assert cfp.tag_limits == (expected.get("min"), expected.get("max")) | self.fields.get("tags") = Sai | Pass |
| U396-WB-02 | Kịch bản dựng trong test: uses configured tags field | assert cfp.tag_limits == (1, 4) | self.fields.get("tags") = Đúng | Pass |

Test tương ứng (pytest node id):

- U396-WB-01: `Unit/whitebox/test_submission_models_cfp_units.py::test_cfp_tag_limits_falls_back_to_default_fields`
- U396-WB-02: `Unit/whitebox/test_submission_models_cfp_units.py::test_cfp_tag_limits_uses_configured_tags_field`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
