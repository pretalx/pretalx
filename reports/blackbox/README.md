# Kiểm thử hộp đen: 400 unit

Bảng test case hộp đen (phân hoạch tương đương theo kiểu phân hoạch yếu, giá trị biên và cận biên) cho 400 unit trong `reports/unit_branch_sample_400.csv`, cùng mã pytest tương ứng.

## Kết quả

| | Số lượng |
|---|---|
| Unit | 400 |
| Test case | 2.627 (Phân hoạch 1.910, Biên 313, Cận biên 404) |
| Kết quả chạy pytest | 2.530 passed, 97 xfailed, 0 failed |

Một test `xfail` là test case mà mã nguồn có vẻ sai (cột kết quả mong đợi có ghi chú `[NGHI LỖI]`). Test vẫn giữ kết quả mong đợi theo bảng và được đánh dấu `@pytest.mark.xfail(strict=True)`.

## Các file

| File | Nội dung |
|---|---|
| `BANG_TEST_HOP_DEN_400_UNIT.xlsx` | Bảng tổng có 3 sheet: Tổng hợp theo unit, Phân hoạch - Biên, Test case |
| `BANG_PHAN_HOACH_400.csv` | Bảng phân hoạch: biến đầu vào, lớp hợp lệ, lớp không hợp lệ, giá trị biên được chọn |
| `BANG_TEST_CASE_HOP_DEN_400.csv` | Bảng test case: mã TC, kỹ thuật, lớp hoặc biên được phủ, tiền điều kiện, đầu vào, kết quả mong đợi |
| `theo_lo/units/<lô>.csv` | Danh sách unit của từng lô |
| `theo_lo/phan_hoach/<lô>.csv` | Bảng phân hoạch của từng lô |
| `theo_lo/testcase/<lô>.csv` | Bảng test case của từng lô |
| `NHAT_KY_SUA_BANG.md` | Các TC được sửa trong bảng sau khi chạy pytest, kèm lý do |
| `merge_blackbox.py` | Gộp các file trong `theo_lo/` thành bảng tổng (CSV + Excel) và kiểm tra độ phủ lớp |

400 unit được chia thành 9 lô theo phân hệ trong `src/pretalx/`:

- `api_schedule`: `api/` và `schedule/`
- `cfp_agenda_person`: `cfp/`, `agenda/` và `person/`
- `common_misc`, `common_tables_forms`, `common_views_mw`: các phần của `common/`
- `mail_event`: `mail/` và `event/`
- `orga_a`, `orga_b`: `orga/`, tức trang quản trị của ban tổ chức, chia làm hai phần
- `submission`: `submission/`

## Mã test case

`U038-BB-07` là test case thứ 7 (`07`) thuộc nhóm hộp đen (`BB`) của unit số 38 (`U038`), tức dòng thứ 38 trong `reports/unit_branch_sample_400.csv`. Các TC của một unit được đánh số theo thứ tự: phân hoạch trước, rồi biên, rồi cận biên.

## Mã pytest

Mã test nằm trong `kiemthu_tests/Unit/blackbox/<lô>/test_<module>.py`. Tên file là đường dẫn file nguồn với `/` đổi thành `_`. Ví dụ `orga_a/test_orga_views_review.py` test file `src/pretalx/orga/views/review.py`.

Mỗi dòng trong bảng ứng với đúng một test, và id của test là mã TC:

- Nếu dùng parametrize thì mã nằm trong ngoặc vuông, ví dụ `test_validate[U203-BB-05]`.
- Nếu viết hàm riêng thì mã nằm trong tên hàm, ví dụ `test_U038_BB_07`.

Các test dùng `tests.factories` và `tests.utils` của pretalx (`make_request`, `make_view`, `make_orga_user`) để dựng dữ liệu. Không test nào copy hay import test có sẵn trong `src/tests`.

Sau khi chạy test, 28 TC mà bảng ghi sai so với mã nguồn đã được sửa trong bảng, và 5 TC đang xfail được bổ sung ghi chú NGHI LỖI. Chi tiết từng TC có trong `NHAT_KY_SUA_BANG.md`.

Chạy toàn bộ:

```powershell
cd kiemthu_tests
python -m pytest -c pytest.ini Unit/blackbox -q --no-cov -n 4
```

Gộp lại bảng tổng (cần `openpyxl` để xuất Excel):

```powershell
python reports/blackbox/merge_blackbox.py
```
