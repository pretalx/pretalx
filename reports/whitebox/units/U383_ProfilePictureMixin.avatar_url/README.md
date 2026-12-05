# U383 · `ProfilePictureMixin.avatar_url`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/person/models/picture.py`](../../../../src/pretalx/person/models/picture.py) dòng 42–50 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 4 nút, E = 4 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 4 − 4 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U383_ProfilePictureMixin_avatar_url.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U383_ProfilePictureMixin_avatar_url.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
41      @cached_property
42      def avatar_url(self):
43          """Relative avatar URL, safe for use in HTML templates served from any
44          host (main site or an event's custom domain).
45  
46          For absolute URLs (API responses, exports, widget data, emails), use
47          :meth:`get_avatar_url` instead.
48          """
49          if self.profile_picture_id:
50              return self.profile_picture.avatar_url
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L49: if self.profile_picture_id"}
  B2["L50: return self.profile_picture.avatar_url"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> EXIT
  B2 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L49→L50 (Đúng) | U383-WB-02 |
| 2 | L49→thoát hàm (Sai) | U383-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U383-WB-01 | Kịch bản dựng trong test: returns none without profile picture | assert subject.avatar_url is None | L49→thoát hàm (Sai) | Pass |
| U383-WB-02 | Kịch bản dựng trong test: returns picture url when present | assert subject.avatar_url == "/media/avatars/7.png" | L49→L50 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U383-WB-01: `Unit/bo_test_c2/test_U383_ProfilePictureMixin_avatar_url.py::test_avatar_url_returns_none_without_profile_picture`
- U383-WB-02: `Unit/bo_test_c2/test_U383_ProfilePictureMixin_avatar_url.py::test_avatar_url_returns_picture_url_when_present`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
