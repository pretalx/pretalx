# U210 · `task_process_image`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tasks.py`](../../../../src/pretalx/common/tasks.py) dòng 18–30 |
| Độ phức tạp Radon (CC) | 5 |
| CFG | N = 7 nút, E = 6 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (đồ thị có P = 2 thành phần rời: E − N + 2P = 3) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U210_task_process_image.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U210_task_process_image.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
17  @app.task(name="pretalx.process_image")
18  def task_process_image(
19      *, model: str, pk: int, field: str, generate_thumbnail: bool, name=None
20  ):
21      from pretalx.common.image import get_image_for_model, process_image  # noqa: PLC0415 -- leaf
22  
23      image = get_image_for_model(model=model, pk=pk, field=field)
24      if not image or (name is not None and image.name != name):
25          return
26      try:
27          with scopes_disabled():
28              process_image(image=image, generate_thumbnail=generate_thumbnail)
29      except (OSError, SyntaxError, ValueError):
30          logger.exception("Could not process image %s", image.path)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L21: from pretalx.common.image import get_image_for_model, proce…"]
  B2{"L23–24: if not image or (name is not None and image.name != name)"}
  B3["L25: return"]
  B4["L26–28: try: … process_image(image=image, ge…"]
  B5["L29–30: except (OSError, SyntaxError,… … logger.exception(#quot;Could …"]
  EXIT(["Kết thúc"])
  START --> B1
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> EXIT
  B4 --> EXIT
  B5 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L24→L25 (Đúng) | U210-WB-02 |
| 2 | L24→L26 (Sai) | U210-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U210-WB-01 | exc_type=<class 'OSError'> | assert "Could not process image /tmp/avatar.png" in caplog.text | L24→L26 (Sai) | Pass |
| U210-WB-02 | Kịch bản dựng trong test: returns when image missing or name mismatch | assert called == [] | L24→L25 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U210-WB-01: `Unit/bo_test_c2/test_U210_task_process_image.py::test_task_process_image_logs_processing_errors[OSError]`
- U210-WB-02: `Unit/bo_test_c2/test_U210_task_process_image.py::test_task_process_image_returns_when_image_missing_or_name_mismatch`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
