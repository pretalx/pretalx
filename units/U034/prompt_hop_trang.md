# 1. NHIỆM VỤ

Bạn là kỹ sư kiểm thử phần mềm. Hãy thiết kế bộ test cho **một hàm hoặc phương thức Python** (gọi là **unit**) ở mục 3 theo phương pháp **kiểm thử luồng điều khiển (CFT)**, sao cho đạt **100% độ phủ nhánh C2**, rồi viết bộ test đó thành **mã nguồn `pytest`** chạy được trong thư mục `kiemthu_tests/Unit/bo_test_c2/`.

- Dự án: **pretalx** (viết bằng Python 3.13 và Django).
- Bộ test cần **kiểm tra đúng kết quả thực tế** của hàm (dùng câu lệnh `assert` hoặc `pytest.raises(...)`), không chỉ gọi hàm cho chạy qua dòng lệnh.

---

# 2. KHÁI NIỆM

- **CFG (đồ thị luồng điều khiển)**: sơ đồ các bước chạy của hàm.
  - Mỗi **node** (đánh số `1, 2, 3, ...`) là một đoạn lệnh chạy liền nhau hoặc một chỗ rẽ nhánh; mũi tên `→` nối các node theo thứ tự thực thi từ `START` tới `EXIT`.
- **Điểm rẽ nhánh**: câu lệnh nơi chương trình chọn hướng đi theo một điều kiện: `if`, `elif`, vòng lặp `for` / `while`, `match/case`.
  - Mỗi `if` / `elif` / `while` có **2 nhánh**: điều kiện `Đúng` (đi vào thân lệnh) và điều kiện `Sai` (bỏ qua thân lệnh).
  - Mỗi vòng `for` có **2 nhánh**: `lặp` (vào thân vòng lặp) và `thoát vòng lặp` (hết phần tử để lặp).
  - Mỗi `match/case` có **2 nhánh**: `khớp` và `không khớp`.
  - Điều kiện ghép trên cùng dòng `if` như `a and b`, `a or b` được công cụ đo phủ tính là **một** điểm rẽ nhánh (gồm nhánh `Đúng` và nhánh `Sai` của cả câu lệnh `if`).
- **Độ phức tạp vòng `V(G)`**:
  - `V(G) = E − N + 2P`, với `N` là tổng số khối trong đồ thị (tính cả `START` và `EXIT`), `E` là tổng số mũi tên nối, `P` là số phần tách rời (thường bằng `1`).
  - Khi đồ thị liền mạch: `V(G) = số điểm rẽ nhánh + 1`.
- **Độ phủ C2 (phủ nhánh)**: mọi nhánh của mọi điểm rẽ nhánh mà công cụ `coverage.py` đo được đều phải được chạy qua ít nhất 1 lần.
  - `C2 = số nhánh đã chạy qua / tổng số nhánh đo được × 100%`.
  - C2 chặt hơn C1 (chỉ yêu cầu mỗi câu lệnh chạy ít nhất 1 lần). Ví dụ `if x > 0: y = 1`: chỉ cần `x > 0` là đạt 100% C1, nhưng C2 cần thêm 1 test với `x <= 0` để đi qua nhánh `Sai`.
- **Test path (đường kiểm thử)**: một đường đi hoàn chỉnh trên CFG từ `START` tới `EXIT`, ghi rõ ở mỗi điểm rẽ nhánh đi theo nhánh nào (ví dụ: `node 1 (L365): Đúng → L371`).
- **Nhánh không thể đi tới**: nhánh mà không có dữ liệu đầu vào nào làm chương trình đi vào được (ví dụ hai điều kiện mâu thuẫn nhau). Nếu gặp phải ghi rõ lý do.
- **Quy tắc kiểm thử vòng lặp**:
  - **Vòng lặp có giới hạn số lần lặp `n`** (ví dụ `for` duyệt danh sách hoặc khoảng có cận trên `n`): kiểm thử với **0, 1, 2, một số ở giữa, `n - 1`, `n`** lần lặp (thêm `n + 1` nếu đầu vào cho phép vượt cận).
  - **Vòng lặp không có giới hạn cố định** (`while` lặp tới khi thỏa điều kiện): kiểm thử **0, 1, 2** lần lặp và **mỗi cách thoát vòng lặp** (`break`, `return`, điều kiện sai) ít nhất 1 lần.
  - Số lần lặp nào không thực hiện được phải ghi rõ lý do.
- **Quy định định dạng kiểu dữ liệu khi chọn giá trị đầu vào**:
  - `int`: số nguyên chuẩn, bước nhảy `±1`.
  - `float` / `Decimal`: trình bày **2 chữ số sau dấu phẩy**, bước nhảy cận ngưỡng `±0.01` (ví dụ `2.24`, `2.25`, `2.26`).
  - `str` / `list` / `set` / `dict`: kích thước nhỏ gọn (tối đa 5 phần tử trừ khi điều kiện đường đi bắt buộc lớn hơn), bước nhảy `±1` ký tự/phần tử.
  - `date`: `YYYY-MM-DD`, bước nhảy `±1 ngày`; `datetime`: `YYYY-MM-DD HH:MM:SS` (UTC, cố định bằng `@freeze_time`), bước nhảy `±1 giây`.
  - Chỉ chọn dữ liệu trên **các biến truyền vào / thuộc tính đầu vào**, không tự sửa trực tiếp biến cục bộ bên trong hàm.
- **Trường hợp `C2 = N/A` (hàm có quyết định nằm gọn trong một biểu thức)**:
  - Trong Python, các quyết định viết gọn trong một biểu thức (`a and b`, `a or b`, `x if c else y`, hoặc `for`/`if` trong biểu thức tạo danh sách/từ điển) không tạo mũi tên rẽ nhánh giữa hai dòng lệnh nên `coverage.py` báo `0 nhánh (C2 = N/A)`.
  - Với trường hợp này, mục 3.2 sẽ cung cấp **danh sách điều kiện con** để bạn thiết kế test sao cho mỗi điều kiện con đều nhận đủ hai kết quả (`Đúng`/`Sai` hoặc `lặp`/`thoát`).

---

# 3. ĐẦU VÀO

## 3.1. Unit cần test
- Mã unit: `U034`
- Tên unit: `etag_cache_page`
- Loại: `hàm`
- Vị trí: `src/pretalx/common/views/cache.py`, dòng `87`–`137`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
  87 | def etag_cache_page(
  88 |     timeout,
  89 |     *,
  90 |     cache_alias=None,
  91 |     key_prefix=None,
  92 |     server_timeout=None,
  93 |     request=None,
  94 |     request_args=None,
  95 |     request_kwargs=None,
  96 |     handler=None,
  97 |     headers=None,
  98 | ):
  99 |     server_timeout = server_timeout or timeout
 100 |     requested_etag = get_requested_etag(request)
 101 |     if callable(key_prefix):
 102 |         key_prefix = key_prefix(request, *request_args, **request_kwargs)
 103 | 
 104 |     cache = caches[cache_alias or "default"]
 105 |     cache_key = get_cache_key(request, key_prefix, "GET", cache=cache_alias)
 106 |     etag_suffix = "_etag"
 107 |     current_etag = cache.get(f"{cache_key}{etag_suffix}") if cache_key else None
 108 | 
 109 |     if current_etag and requested_etag and current_etag != requested_etag:
 110 |         current_etag = None
 111 |     elif requested_etag and current_etag == requested_etag:
 112 |         return patched_response(HttpResponseNotModified(), timeout, headers=headers)
 113 | 
 114 |     if cache_key and (cached_response := cache.get(cache_key)):
 115 |         return patched_response(cached_response, timeout, headers=headers)
 116 | 
 117 |     response = cache_page(
 118 |         timeout=server_timeout, cache=cache_alias, key_prefix=key_prefix
 119 |     )(handler)(request, *request_args, **request_kwargs)
 120 |     if not should_cache(request, response):
 121 |         return patched_response(response, timeout, headers=headers)
 122 | 
 123 |     cache_key = cache_key or learn_cache_key(
 124 |         request, response, timeout, key_prefix, cache=cache_alias
 125 |     )
 126 | 
 127 |     if not current_etag:
 128 |         current_etag = get_etag(response)
 129 |         cache.set(f"{cache_key}{etag_suffix}", current_etag, timeout=server_timeout)
 130 | 
 131 |     # If an ETag was requested and we forgot about it, but now our response matches the
 132 |     # requested ETag, return 304
 133 |     if requested_etag and current_etag == requested_etag:
 134 |         return patched_response(HttpResponseNotModified(), timeout, headers=headers)
 135 | 
 136 |     response["ETag"] = f'"{current_etag}"'
 137 |     return patched_response(response, timeout, headers=headers)
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 7 (Tổng nhánh C2: 14; N = 17, E = 23, V(G) = 8)

START → 1
1   L99–101: server_timeout = server_timeout or timeout … if callable(key_prefix):   đúng → 2   sai → 3
2   L102: key_prefix = key_prefix(request, *request_args, **request_kwargs)   → 3
3   L104–109: cache = caches[cache_alias or "default"] … if current_etag and requested_etag and curre…   đúng → 4   sai → 5
4   L110: current_etag = None   → 7
5   L111: elif requested_etag and current_etag == requested_etag:   đúng → 6   sai → 7
6   L112: return patched_response(HttpResponseNotModified(), timeout, headers=headers)   → EXIT
7   L114: if cache_key and (cached_response := cache.get(cache_key)):   đúng → 8   sai → 9
8   L115: return patched_response(cached_response, timeout, headers=headers)   → EXIT
9   L117–120: response = cache_page( … if not should_cache(request, response):   đúng → 10   sai → 11
10  L121: return patched_response(response, timeout, headers=headers)   → EXIT
11  L123–127: cache_key = cache_key or learn_cache_key( … if not current_etag:   đúng → 12   sai → 13
12  L128–129: current_etag = get_etag(response) … cache.set(f"{cache_key}{etag_suffix}", curre…   → 13
13  L133: if requested_etag and current_etag == requested_etag:   đúng → 14   sai → 15
14  L134: return patched_response(HttpResponseNotModified(), timeout, headers=headers)   → EXIT
15  L136–137: response["ETag"] = f'"{current_etag}"' … return patched_response(response, timeout, h…   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L101→L102 (Đúng)
  2. L101→L104 (Sai)
  3. L109→L110 (Đúng)
  4. L109→L111 (Sai)
  5. L111→L112 (Đúng)
  6. L111→L114 (Sai)
  7. L114→L115 (Đúng)
  8. L114→L117 (Sai)
  9. L120→L121 (Đúng)
  10. L120→L123 (Sai)
  11. L127→L128 (Đúng)
  12. L127→L133 (Sai)
  13. L133→L134 (Đúng)
  14. L133→L136 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit/bo_test_c2/test_U034_etag_cache_page.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.common.views.cache`
- Chữ ký gọi: `def etag_cache_page(timeout, *, cache_alias=None, key_prefix=None, server_timeout=None, request=None, request_args=None, request_kwargs=None, handler=None, headers=None)`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Đối tượng HTTP request (có thể tạo bằng make_request)

---

# 4. YÊU CẦU ĐỐI VỚI BỘ TEST

1. **Phủ 100% nhánh C2**: mọi nhánh (đúng và sai / lặp và thoát) trong CFG ở mục 3.2 đều phải có ít nhất 1 test đi qua (nếu `C2 = N/A`, phủ hết các kết quả của từng điều kiện con).
2. **Dùng ít test nhất có thể**: một test nên đi qua nhiều nhánh chưa được phủ; có thể gom các trường hợp cùng cấu trúc bằng `@pytest.mark.parametrize`.
3. **Mỗi test ứng với một test path**: ghi rõ đường đi qua các node và các nhánh mà test đó phủ.
4. **Dữ liệu đầu vào rõ ràng, đúng định dạng kiểu dữ liệu và tái lập được**:
   - Tuân thủ quy định định dạng ở mục 2 (`int` bước `±1`, `float` 2 chữ số sau dấu phẩy bước `±0.01`, `date` `±1 ngày`, `datetime` `±1 giây`, tập hợp nhỏ gọn).
   - Nếu dùng thời gian hiện tại, cố định bằng `@freeze_time(...)` hoặc dùng độ lệch ngày cố định (`timedelta`).
   - Không phụ thuộc mạng, không đọc file ngoài dự kiến; nếu dùng số ngẫu nhiên phải đặt seed cố định.
5. **Kiểm tra kết quả trả về / ngoại lệ**: mỗi test phải có câu lệnh kiểm tra `assert` hoặc `pytest.raises(...)`.

---

# 5. CÁC BƯỚC THỰC HIỆN

1. Đọc mã nguồn (mục 3.1) và CFG / bảng điều kiện (mục 3.2).
2. Liệt kê tất cả các nhánh cần phủ (hoặc các điều kiện con nếu `C2 = N/A`).
3. Chọn các test path từ `START` tới `EXIT` sao cho phủ hết mọi nhánh có thể đi tới.
4. Với mỗi test path: xác định điều kiện đường đi → chọn bộ `Input` cụ thể thỏa điều kiện đó → xác định `Expected Output (EO)`.
5. Viết code `pytest` hoàn chỉnh, kiểm tra lại từng nhánh ở mục 3.2 xem đã có test phủ hết chưa.

---

# 6. KẾT QUẢ CẦN TRẢ VỀ

**A. Test paths**

| Path | Đường đi (theo số node) | Các nhánh C2 / điều kiện đi qua |
|---|---|---|
| `P1` | `START → 1 → 2 → ... → EXIT` | `node 1 (L...): Đúng; ...` |

**B. Bộ test case**

| Test Case ID | Path | Input | Expected Output (EO) (`assert`) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| `U034-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_c2/test_U034_etag_cache_page.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
