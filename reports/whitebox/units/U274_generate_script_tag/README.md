# U274 · `generate_script_tag`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/templatetags/vite.py`](../../../../src/pretalx/common/templatetags/vite.py) dòng 27–33 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 6 nút, E = 6 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 6 − 6 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U274_generate_script_tag.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U274_generate_script_tag.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
27  def generate_script_tag(path, attrs):
28      all_attrs = " ".join(f'{key}="{value}"' for key, value in attrs.items())
29      if settings.VITE_DEV_MODE:
30          src = urljoin(settings.VITE_DEV_SERVER, path)
31      else:
32          src = urljoin(settings.STATIC_URL, path)
33      return f'<script {all_attrs} src="{src}"></script>'
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L28–29: if settings.VITE_DEV_MODE"}
  B2["L30: src = urljoin(settings.VITE_DEV_SERVER, path)"]
  B3["L32: src = urljoin(settings.STATIC_URL, path)"]
  B4["L33: return f'#lt;script {all_attrs} src=#quot;{src}#quot;#gt;#lt;/script#gt;'"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B4
  B3 --> B4
  B4 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L29→L30 (Đúng) | U274-WB-01 |
| 2 | L29→L32 (Sai) | U274-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U274-WB-01 | Kịch bản dựng trong test: dev mode | assert ( result == '<script type="module" defer="" src="http://localhost:5173/src/main.js"></script>' ) | L29→L30 (Đúng) | Pass |
| U274-WB-02 | Kịch bản dựng trong test: static mode | assert result == '<script src="/static/assets/app.js"></script>' | L29→L32 (Sai) | Pass |

Test tương ứng (pytest node id):

- U274-WB-01: `Unit/bo_test_c2/test_U274_generate_script_tag.py::test_generate_script_tag_dev_mode`
- U274-WB-02: `Unit/bo_test_c2/test_U274_generate_script_tag.py::test_generate_script_tag_static_mode`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
