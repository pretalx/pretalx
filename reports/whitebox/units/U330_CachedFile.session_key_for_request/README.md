# U330 · `CachedFile.session_key_for_request`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/models/file.py`](../../../../src/pretalx/common/models/file.py) dòng 44–46 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 4 nút, E = 4 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 4 − 4 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U330_CachedFile_session_key_for_request.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U330_CachedFile_session_key_for_request.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
43      @staticmethod
44      def session_key_for_request(request, salt):
45          if key := request.session.session_key:
46              return f"{key}!{salt}"
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L45: if (key := request.session.session_key)"}
  B2["L46: return f#quot;{key}!{salt}#quot;"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> EXIT
  B2 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L45→L46 (Đúng) | U330-WB-02 |
| 2 | L45→thoát hàm (Sai) | U330-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U330-WB-01 | session_key=None | assert CachedFile.session_key_for_request(request, "export") is None | L45→thoát hàm (Sai) | Pass |
| U330-WB-02 | Kịch bản dựng trong test: returns salted key when present | assert CachedFile.session_key_for_request(request, "export") == "session-123!export" | L45→L46 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U330-WB-01: `Unit/bo_test_c2/test_U330_CachedFile_session_key_for_request.py::test_session_key_for_request_returns_none_when_session_key_missing[None]`
- U330-WB-02: `Unit/bo_test_c2/test_U330_CachedFile_session_key_for_request.py::test_session_key_for_request_returns_salted_key_when_present`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
