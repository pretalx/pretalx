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
- Mã unit: `U021`
- Tên unit: `ApiPermission._has_permission`
- Loại: `phương thức`
- Vị trí: `src/pretalx/api/permissions.py`, dòng `29`–`85`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
  29 |     def _has_permission(self, view, obj, request):
  30 |         """
  31 |         We check multiple levels of permissions:
  32 |         - Is the auth token active in the first place (not expired)
  33 |         - Does the auth token have access to the event
  34 |         - Does the auth token have access to the endpoint (with the method used)
  35 |         - Does the user have the required additional object-level permissions
  36 |         """
  37 |         event = getattr(request, "event", None)
  38 |         if token := request.auth:
  39 |             if event:
  40 |                 if not token.all_events and event not in token.limit_events.all():
  41 |                     return False
  42 |                 # Reviewers can only access the API if they are allowed to see
  43 |                 # speaker names in this phase / by their team settings — otherwise
  44 |                 # we can’t guarantee that ?expand= lookups won’t leak
  45 |                 # non-anonymised information.
  46 |                 if is_only_reviewer(request.user, event) and not can_view_speaker_names(
  47 |                     request.user, event
  48 |                 ):
  49 |                     return False
  50 |             elif (
  51 |                 organiser := getattr(request, "organiser", None)
  52 |             ) and not token.all_events:
  53 |                 # Organiser-level endpoints can only be reached if the token
  54 |                 # covers all existing events, either implicitly via all_events
  55 |                 # or explicitly by listing them all.
  56 |                 # If an organiser has no events yet, only tokens valid for
  57 |                 # all_events can be used for organiser-level endpoints.
  58 |                 coverage = organiser.events.aggregate(
  59 |                     total=Count("pk"),
  60 |                     uncovered=Count("pk", filter=~Q(pk__in=token.limit_events.all())),
  61 |                 )
  62 |                 if not coverage["total"] or coverage["uncovered"]:
  63 |                     return False
  64 |             endpoint = getattr(view, "endpoint", None)
  65 |             if endpoint:
  66 |                 permission_action = "retrieve" if view.action == "log" else view.action
  67 |                 if not token.has_endpoint_permission(endpoint, permission_action):
  68 |                     return False
  69 | 
  70 |         if view.detail and not obj:
  71 |             # Early out as DRF will check permissions on detail endpoints twice,
  72 |             # once without an object passed and once with.
  73 |             return True
  74 | 
  75 |         permission_object = self.get_permission_object(
  76 |             view, obj, request, detail=view.detail
  77 |         )
  78 |         permission_map = getattr(view, "permission_map", None) or {}
  79 |         # The log endpoint should behave like the retrieve endpoint
  80 |         permission_action = "retrieve" if view.action == "log" else view.action
  81 |         permission_required = permission_map.get(permission_action)
  82 |         if not permission_required:
  83 |             model_action = MODEL_PERMISSION_MAP.get(permission_action, view.action)
  84 |             permission_required = view.queryset.model.get_perm(model_action)
  85 |         return request.user.has_perm(permission_required, permission_object)
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 10 (Tổng nhánh C2: 20; N = 19, E = 28, V(G) = 11)

START → 1
1   L37–38: event = getattr(request, "event", None) … if token := request.auth:   sai → 13   đúng → 2
2   L39: if event:   đúng → 3   sai → 7
3   L40: if not token.all_events and event not in token.limit_events.all():   đúng → 4   sai → 5
4   L41: return False   → EXIT
5   L46: if is_only_reviewer(request.user, event) and not can_view_speaker_names(   sai → 10   đúng → 6
6   L49: return False   → EXIT
7   L50: elif (   sai → 10   đúng → 8
8   L58–62: coverage = organiser.events.aggregate( … if not coverage["total"] or coverage["uncove…   sai → 10   đúng → 9
9   L63: return False   → EXIT
10  L64–65: endpoint = getattr(view, "endpoint", None) … if endpoint:   đúng → 11   sai → 13
11  L66–67: permission_action = "retrieve" if view.actio… … if not token.has_endpoint_permission(endpoin…   đúng → 12   sai → 13
12  L68: return False   → EXIT
13  L70: if view.detail and not obj:   đúng → 14   sai → 15
14  L73: return True   → EXIT
15  L75–82: permission_object = self.get_permission_obje… … if not permission_required:   đúng → 16   sai → 17
16  L83–84: model_action = MODEL_PERMISSION_MAP.get(perm… … permission_required = view.queryset.model.ge…   → 17
17  L85: return request.user.has_perm(permission_required, permission_object)   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L38→L39 (Đúng)
  2. L38→L70 (Sai)
  3. L39→L40 (Đúng)
  4. L39→L50 (Sai)
  5. L40→L41 (Đúng)
  6. L40→L46 (Sai)
  7. L46→L49 (Đúng)
  8. L46→L64 (Sai)
  9. L50→L58 (Đúng)
  10. L50→L64 (Sai)
  11. L62→L63 (Đúng)
  12. L62→L64 (Sai)
  13. L65→L66 (Đúng)
  14. L65→L70 (Sai)
  15. L67→L68 (Đúng)
  16. L67→L70 (Sai)
  17. L70→L73 (Đúng)
  18. L70→L75 (Sai)
  19. L82→L83 (Đúng)
  20. L82→L85 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit/bo_test_c2/test_U021_ApiPermission__has_permission.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.api.permissions`
- Chữ ký gọi: `def _has_permission(self, view, obj, request)`
- Phương thức của lớp `ApiPermission`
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
| `U021-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_c2/test_U021_ApiPermission__has_permission.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
