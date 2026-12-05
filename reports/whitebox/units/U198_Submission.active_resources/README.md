# U198 · `Submission.active_resources`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 8/8 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/models/submission.py`](../../../../src/pretalx/submission/models/submission.py) dòng 636–643 |
| Độ phức tạp Radon (CC) | 6 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 1 |
| File test | [`test_submission_models_submission_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_models_submission_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
635      @cached_property
636      def active_resources(self):
637          resources = [
638              resource
639              for resource in self.resources.all()
640              if resource.link or (resource.resource and resource.resource.name != "None")
641          ]
642          resources.sort(key=lambda resource: resource.link or "")
643          return resources
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L637–643: resources = [ … return resources"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `for resource in self.resources.all()` (L639) | vòng lặp for | lặp: U198-WB-01 | thoát: U198-WB-01 |
| 2 | `resource.link` (L640) | lọc comprehension | Đúng: U198-WB-01 | Sai: U198-WB-01 |
| 3 | `resource.resource` (L640) | lọc comprehension | Đúng: U198-WB-01 | Sai: U198-WB-01 |
| 4 | `resource.link` (L642) | toán hạng or | Đúng: U198-WB-01 | Sai: U198-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U198-WB-01 | Kịch bản dựng trong test: filters and sorts | assert result == [r_file, r_link_a, r_link_b] | for resource in self.resources.all() = lặp; for resource in self.resources.all() = thoát; resource.link = Sai; resource.link = Đúng; resource.resource = Sai; resource.resource = Đúng; resource.link = Sai; resource.link = Đúng | Pass |

Test tương ứng (pytest node id):

- U198-WB-01: `Unit/whitebox/test_submission_models_submission_units.py::test_submission_active_resources_filters_and_sorts`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
