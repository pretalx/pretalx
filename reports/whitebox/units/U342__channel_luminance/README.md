# U342 · `_channel_luminance`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/ui.py`](../../../../src/pretalx/common/ui.py) dòng 112–113 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_U342_channel_luminance.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U342_channel_luminance.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
112  def _channel_luminance(c):
113      return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L113: return c / 12.92 if c #lt;= 0.03928 else ((c + 0.055) / 1.055)…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `c <= 0.03928` (L113) | biểu thức ba ngôi | Đúng: U342-WB-01 | Sai: U342-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U342-WB-01 | channel=0.0 | expected=0.0 ¦ assert _channel_luminance(channel) == pytest.approx(expected) | c <= 0.03928 = Đúng | Pass |
| U342-WB-02 | channel=0.5 | expected=0.21404114048223255 ¦ assert _channel_luminance(channel) == pytest.approx(expected) | c <= 0.03928 = Sai | Pass |

Test tương ứng (pytest node id):

- U342-WB-01: `Unit/bo_test_c2/test_U342_channel_luminance.py::test_channel_luminance[0.0-0.0]`
- U342-WB-02: `Unit/bo_test_c2/test_U342_channel_luminance.py::test_channel_luminance[0.5-0.21404114048223255]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
