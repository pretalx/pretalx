# U275 · `get_database_info`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 3/4 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/update_check.py`](../../../../src/pretalx/common/update_check.py) dòng 35–46 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_common_update_check_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_update_check_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
35  def get_database_info():
36      # Best-effort telemetry via Django's backend API. Any failure must degrades
37      # to "unknown" rather than aborting the update check.
38      vendor = "unknown"
39      version = "unknown"
40      try:
41          vendor = connection.vendor
42          version = ".".join(str(part) for part in connection.get_database_version())
43      except Exception as e:  # noqa: BLE001 -- never break telemetry
44          logger.debug("Could not determine database info: %s", e)
45  
46      return {"type": vendor, "version": version}
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L38–46: vendor = #quot;unknown#quot; … return {#quot;type#quot;: ven…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `for part in connection.get_database_version()` (L42) | vòng lặp for | lặp: U275-WB-01 | thoát: U275-WB-01 |
| 2 | `except Exception` (L43) | except | khớp: U275-WB-02 | không khớp: **chưa phủ** |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U275-WB-01 | Kịch bản dựng trong test: success | assert uc.get_database_info() == {"type": "postgresql", "version": "16.2"} | for part in connection.get_database_version() = lặp; for part in connection.get_database_version() = thoát | Pass |
| U275-WB-02 | Kịch bản dựng trong test: falls back on exception | assert uc.get_database_info() == {"type": "sqlite", "version": "unknown"} | except Exception = khớp | Pass |

Test tương ứng (pytest node id):

- U275-WB-01: `Unit/whitebox/test_common_update_check_units.py::test_get_database_info_success`
- U275-WB-02: `Unit/whitebox/test_common_update_check_units.py::test_get_database_info_falls_back_on_exception`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
