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
- Mã unit: `V2-022`
- Tên unit: `check_access_permissions`
- Loại: `hàm`
- Vị trí: `src/pretalx/event/validators/organiser.py`, dòng `9`–`74`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
   9 | def check_access_permissions(organiser, exclude_team=None):
  10 |     """Validate that an organiser still has the required team coverage.
  11 | 
  12 |     Run inside a transaction after any team or permission change. Raises if
  13 |     coverage is broken, returns a list of ``(code, message)`` warnings for
  14 |     softer issues that should be surfaced but not block the change.
  15 | 
  16 |     Pass ``exclude_team`` to dry-run the deletion of that team.
  17 |     """
  18 |     warnings = []
  19 |     qs = (
  20 |         organiser.teams.all()
  21 |         .annotate(member_count=Count("members"))
  22 |         .filter(member_count__gt=0)
  23 |         .prefetch_related("limit_events")
  24 |     )
  25 |     if exclude_team is not None:
  26 |         qs = qs.exclude(pk=exclude_team.pk)
  27 |     teams = list(qs)  # Prevent knock-on queries
  28 |     if not [t for t in teams if t.can_change_teams]:
  29 |         raise ValidationError(
  30 |             _(
  31 |                 "There must be at least one team with the permission to change teams, as otherwise nobody can create new teams or grant permissions to existing teams."
  32 |             )
  33 |         )
  34 |     if not [t for t in teams if t.can_create_events]:
  35 |         warnings.append(
  36 |             (
  37 |                 "no_can_create_events",
  38 |                 _("Nobody on your teams has the permission to create new events."),
  39 |             )
  40 |         )
  41 |     if not [t for t in teams if t.can_change_organiser_settings]:
  42 |         warnings.append(
  43 |             (
  44 |                 "no_can_change_organiser_settings",
  45 |                 _(
  46 |                     "Nobody on your teams has the permission to change organiser-level settings."
  47 |                 ),
  48 |             )
  49 |         )
  50 | 
  51 |     for event in organiser.events.all():
  52 |         event_teams = [
  53 |             t for t in teams if t.all_events or event in t.limit_events.all()
  54 |         ]
  55 |         if not event_teams:
  56 |             raise ValidationError(
  57 |                 str(
  58 |                     _(
  59 |                         "There must be at least one team with access to every event. Currently, nobody has access to {event_name}."
  60 |                     )
  61 |                 ).format(event_name=event.name)
  62 |             )
  63 |         if not [t for t in event_teams if t.can_change_event_settings]:
  64 |             warnings.append(
  65 |                 (
  66 |                     "no_can_change_event_settings",
  67 |                     str(
  68 |                         _(
  69 |                             "Nobody on your teams has the permissions to change settings for the event {event_name}"
  70 |                         )
  71 |                     ).format(event_name=event.name),
  72 |                 )
  73 |             )
  74 |     return warnings
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 7 (Tổng nhánh C2: 14; N = 16, E = 22, V(G) = 8)

START → 1
1   L18–25: warnings = [] … if exclude_team is not None:   đúng → 2   sai → 3
2   L26: qs = qs.exclude(pk=exclude_team.pk)   → 3
3   L27–28: teams = list(qs) # Prevent knock-on queries … if not [t for t in teams if t.can_change_tea…   đúng → 4   sai → 5
4   L29: raise ValidationError(   → EXIT
5   L34: if not [t for t in teams if t.can_create_events]:   đúng → 6   sai → 7
6   L35: warnings.append(   → 7
7   L41: if not [t for t in teams if t.can_change_organiser_settings]:   đúng → 8   sai → 9
8   L42: warnings.append(   → 9
9   L51: for event in organiser.events.all():   lặp → 10   thoát vòng lặp → 14
10  L52–55: event_teams = [ … if not event_teams:   đúng → 11   sai → 12
11  L56: raise ValidationError(   → EXIT
12  L63: if not [t for t in event_teams if t.can_change_event_settings]:   đúng → 13   sai → 9
13  L64: warnings.append(   → 9
14  L74: return warnings   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L25→L26 (Đúng)
  2. L25→L27 (Sai)
  3. L28→L29 (Đúng)
  4. L28→L34 (Sai)
  5. L34→L35 (Đúng)
  6. L34→L41 (Sai)
  7. L41→L42 (Đúng)
  8. L41→L51 (Sai)
  9. L51→L52 (lặp)
  10. L51→L74 (thoát vòng lặp)
  11. L55→L56 (Đúng)
  12. L55→L63 (Sai)
  13. L63→L51 (Sai)
  14. L63→L64 (Đúng)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_022_check_access_permissions.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.event.validators.organiser`
- Chữ ký gọi: `def check_access_permissions(organiser, exclude_team=None)`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Ngôn ngữ / chuỗi dịch (translation); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.event.validators.organiser import check_access_permissions; check_access_permissions(...)`
- Số lời gọi cần thay bằng stub: `1` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: truy cập CSDL qua ORM/transaction (thay bằng stub): Count | gọi trên tham số đầu vào (driver truyền đối tượng giả): organiser.teams.all().annotate(member_count=Count('members'…, organiser.events.all, organiser.teams.all().annotate, organiser.teams.all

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
| `V2-022-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_022_check_access_permissions.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
