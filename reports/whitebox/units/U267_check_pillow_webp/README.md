# U267 · `check_pillow_webp`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/checks.py`](../../../../src/pretalx/common/checks.py) dòng 247–266 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 6 nút, E = 6 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 6 − 6 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U267_check_pillow_webp.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U267_check_pillow_webp.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
246  @register()
247  def check_pillow_webp(app_configs, **kwargs):
248      if app_configs:
249          return []
250      from PIL import features  # noqa: PLC0415 -- slow import
251  
252      if not features.check("webp"):
253          return [
254              CheckMessage(
255                  level=WARNING,
256                  msg="Pillow is installed without WebP support; image uploads will not be processed and thumbnails will not be generated.",
257                  hint=(
258                      "pretalx will keep working and serve uploaded images at their original resolution, "
259                      "but you should install libwebp on the host and reinstall Pillow from source in the venv "
260                      "(e.g. `pip install --force-reinstall --no-cache-dir --no-binary :all: Pillow`). "
261                      "Verify with `python -c 'from PIL import features; features.pilinfo()'`."
262                  ),
263                  id="pretalx.W005",
264              )
265          ]
266      return []
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L248–249: if app_configs: … return []"]
  B2{"L252: if not features.check('webp')"}
  B3["L253: return ["]
  B4["L266: return []"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> EXIT
  B4 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L252→L253 (Đúng) | U267-WB-02 |
| 2 | L252→L266 (Sai) | U267-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U267-WB-01 | Kịch bản dựng trong test: ok when webp supported | assert checks.check_pillow_webp(app_configs=None) == [] | L252→L266 (Sai) | Pass |
| U267-WB-02 | Kịch bản dựng trong test: warns when webp unsupported | assert len(messages) == 1; assert messages[0].level == WARNING; assert messages[0].id == "pretalx.W005" | L252→L253 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U267-WB-01: `Unit/bo_test_c2/test_U267_check_pillow_webp.py::test_check_pillow_webp_ok_when_webp_supported`
- U267-WB-02: `Unit/bo_test_c2/test_U267_check_pillow_webp.py::test_check_pillow_webp_warns_when_webp_unsupported`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
