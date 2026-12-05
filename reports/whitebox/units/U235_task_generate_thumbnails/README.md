# U235 · `task_generate_thumbnails`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tasks.py`](../../../../src/pretalx/common/tasks.py) dòng 34–51 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 8 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (đồ thị có P = 2 thành phần rời: E − N + 2P = 4) |
| Nhánh C2 | 4/4 |
| Số test case | 2 |
| File test | [`test_U235_task_generate_thumbnails.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U235_task_generate_thumbnails.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
33  @app.task(name="pretalx.generate_thumbnails")
34  def task_generate_thumbnails(*, model: str, pk: int, field: str):
35      from pretalx.common.image import (  # noqa: PLC0415 -- leaf
36          THUMBNAIL_SIZES,
37          create_thumbnail,
38          get_image_for_model,
39      )
40  
41      image = get_image_for_model(model=model, pk=pk, field=field)
42      if not image:
43          return
44      for size in THUMBNAIL_SIZES:
45          try:
46              with scopes_disabled():
47                  create_thumbnail(image, size)
48          except (OSError, SyntaxError, ValueError):
49              logger.exception(
50                  "Could not regenerate %s thumbnail for %s", size, image.path
51              )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L35: from pretalx.common.image import ( # noqa: PLC0415 -- leaf"]
  B2{"L41–42: if not image"}
  B3["L43: return"]
  B4{"L44: for size in THUMBNAIL_SIZES"}
  B5["L45–47: try: … create_thumbnail(image, size)"]
  B6["L48–49: except (OSError, SyntaxError,… … logger.exception("]
  EXIT(["Kết thúc"])
  START --> B1
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> EXIT
  B4 -- lặp --> B5
  B4 -- thoát vòng lặp --> EXIT
  B5 --> B4
  B6 --> B4
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L42→L43 (Đúng) | U235-WB-02 |
| 2 | L42→L44 (Sai) | U235-WB-01 |
| 3 | L44→L45 (lặp) | U235-WB-01 |
| 4 | L44→thoát hàm (thoát vòng lặp) | U235-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U235-WB-01 | Kịch bản dựng trong test: creates and logs errors | assert created == [(image, "tiny")]; assert "Could not regenerate large thumbnail for /tmp/avatar.png" in caplog.text | L42→L44 (Sai); L44→L45 (lặp); L44→thoát hàm (thoát vòng lặp) | Pass |
| U235-WB-02 | Kịch bản dựng trong test: returns when no image | assert created == [] | L42→L43 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U235-WB-01: `Unit/bo_test_c2/test_U235_task_generate_thumbnails.py::test_task_generate_thumbnails_creates_and_logs_errors`
- U235-WB-02: `Unit/bo_test_c2/test_U235_task_generate_thumbnails.py::test_task_generate_thumbnails_returns_when_no_image`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
