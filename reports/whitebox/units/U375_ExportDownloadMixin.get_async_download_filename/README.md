# U375 · `ExportDownloadMixin.get_async_download_filename`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/exports.py`](../../../../src/pretalx/orga/views/exports.py) dòng 205–210 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_U375_ExportDownloadMixin_get_async_download_filename.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U375_ExportDownloadMixin_get_async_download_filename.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
205      def get_async_download_filename(self):
206          name = slugify(self.get_export_name()) or "export"
207          timestamp = localtime(timezone=self.request.event.tz).strftime("%Y-%m-%d_%H-%M")
208          return (
209              f"{self.request.event.slug}_{name}_{timestamp}.{self.serializer.extension}"
210          )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L206–208: name = slugify(self.get_expor… … return ("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `slugify(self.get_export_name())` (L206) | toán hạng or | Đúng: U375-WB-02 | Sai: U375-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U375-WB-01 | export_name='!!!' | expected_slug='export' ¦ assert result == f"conf25_{expected_slug}_2025-03-04_15-30.csv" | slugify(self.get_export_name()) = Sai | Pass |
| U375-WB-02 | export_name='Talks Export' | expected_slug='talks-export' ¦ assert result == f"conf25_{expected_slug}_2025-03-04_15-30.csv" | slugify(self.get_export_name()) = Đúng | Pass |

Test tương ứng (pytest node id):

- U375-WB-01: `Unit/bo_test_c2/test_U375_ExportDownloadMixin_get_async_download_filename.py::test_export_download_mixin_get_async_download_filename[!!!-export]`
- U375-WB-02: `Unit/bo_test_c2/test_U375_ExportDownloadMixin_get_async_download_filename.py::test_export_download_mixin_get_async_download_filename[Talks Export-talks-export]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
