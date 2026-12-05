# U331 · `ActivityLog.json_data`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/models/log.py`](../../../../src/pretalx/common/models/log.py) dòng 62–64 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_U331_ActivityLog_json_data.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U331_ActivityLog_json_data.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
61      @cached_property
62      def json_data(self):
63          # Kept for backwards compatibility, as well as to avoid None-checks
64          return self.data or {}
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L64: return self.data or {}"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `self.data` (L64) | toán hạng or | Đúng: U331-WB-01 | Sai: U331-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U331-WB-01 | Kịch bản dựng trong test: activity log json data returns data when truthy | assert ActivityLog.json_data.func(instance) == {"action": "update"} | self.data = Đúng | Pass |
| U331-WB-02 | raw_data=None | assert ActivityLog.json_data.func(instance) == {} | self.data = Sai | Pass |

Test tương ứng (pytest node id):

- U331-WB-01: `Unit/bo_test_c2/test_U331_ActivityLog_json_data.py::test_activity_log_json_data_returns_data_when_truthy`
- U331-WB-02: `Unit/bo_test_c2/test_U331_ActivityLog_json_data.py::test_activity_log_json_data_returns_empty_dict_when_falsy[None]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
