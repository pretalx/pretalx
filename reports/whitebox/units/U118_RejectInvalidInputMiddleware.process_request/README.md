# U118 · `RejectInvalidInputMiddleware.process_request`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/middleware/security.py`](../../../../src/pretalx/common/middleware/security.py) dòng 31–52 |
| Độ phức tạp Radon (CC) | 9 |
| CFG | N = 6 nút, E = 7 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 7 − 6 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 3 |
| File test | [`test_U118_RejectInvalidInputMiddleware_process_request.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U118_RejectInvalidInputMiddleware_process_request.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
31      def process_request(self, request):
32          if (
33              "\x00" in request.path
34              or "\x00" in request.META["QUERY_STRING"]
35              or "%00" in request.META["QUERY_STRING"]
36          ):
37              raise BadRequest("Invalid characters in input.")
38  
39          # Multipart form data can contain legitimate null bytes, so we stick
40          # to x-ww-form-urlencoded. PUT and PATCH do not populate request.POST,
41          # so we would have to parse request.body. Scanners stick to GET and
42          # POST most of the time, so that's not worth it for now.
43          if (
44              request.method == "POST"
45              and request.content_type == "application/x-www-form-urlencoded"
46              and any(
47                  "\x00" in item
48                  for key, value_list in request.POST.lists()
49                  for item in (key, *value_list)
50              )
51          ):
52              raise BadRequest("Invalid characters in input.")
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L32: if '\x00' in request.path or '\x00' in request.META['QUERY_…"}
  B2["L37: raise BadRequest(#quot;Invalid characters in input.#quot;)"]
  B3{"L43: if request.method == 'POST' and request.content_type == 'ap…"}
  B4["L52: raise BadRequest(#quot;Invalid characters in input.#quot;)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> EXIT
  B4 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L32→L37 (Đúng) | U118-WB-03 |
| 2 | L32→L43 (Sai) | U118-WB-02, U118-WB-01 |
| 3 | L43→L52 (Đúng) | U118-WB-02 |
| 4 | L43→thoát hàm (Sai) | U118-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U118-WB-01 | Kịch bản dựng trong test: reject invalid input allows clean get and post | assert mw.process_request(get_req) is None; assert mw.process_request(post_req) is None | L32→L43 (Sai); L43→thoát hàm (Sai) | Pass |
| U118-WB-02 | Kịch bản dựng trong test: reject invalid input blocks null bytes in form post | ném BadRequest | L32→L43 (Sai); L43→L52 (Đúng) | Pass |
| U118-WB-03 | path='/hello'; query_string='a=1%002' | ném BadRequest | L32→L37 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U118-WB-01: `Unit/bo_test_c2/test_U118_RejectInvalidInputMiddleware_process_request.py::test_reject_invalid_input_allows_clean_get_and_post`
- U118-WB-02: `Unit/bo_test_c2/test_U118_RejectInvalidInputMiddleware_process_request.py::test_reject_invalid_input_blocks_null_bytes_in_form_post`
- U118-WB-03: `Unit/bo_test_c2/test_U118_RejectInvalidInputMiddleware_process_request.py::test_reject_invalid_input_blocks_null_bytes_in_path_or_query[/hello-a=1%002]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
