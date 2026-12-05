# U352 · `BaseRichMailTextPlaceholder.explanation`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/mail/domain/placeholders.py`](../../../../src/pretalx/mail/domain/placeholders.py) dòng 196–197 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_U352_BaseRichMailTextPlaceholder_explanation.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U352_BaseRichMailTextPlaceholder_explanation.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
195      @property
196      def explanation(self):
197          return self._explanation or ""
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L197: return self._explanation or #quot;#quot;"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `self._explanation` (L197) | toán hạng or | Đúng: U352-WB-02 | Sai: U352-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U352-WB-01 | explanation=None | expected='' ¦ assert placeholder.explanation == expected | self._explanation = Sai | Pass |
| U352-WB-02 | explanation='Speaker display name' | expected='Speaker display name' ¦ assert placeholder.explanation == expected | self._explanation = Đúng | Pass |

Test tương ứng (pytest node id):

- U352-WB-01: `Unit/bo_test_c2/test_U352_BaseRichMailTextPlaceholder_explanation.py::test_base_rich_mail_text_placeholder_explanation[None-]`
- U352-WB-02: `Unit/bo_test_c2/test_U352_BaseRichMailTextPlaceholder_explanation.py::test_base_rich_mail_text_placeholder_explanation[Speaker display name-Speaker display name]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
