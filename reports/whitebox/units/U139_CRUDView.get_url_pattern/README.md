# U139 · `CRUDView.get_url_pattern`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 14/14 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/views/generic.py`](../../../../src/pretalx/common/views/generic.py) dòng 629–640 |
| Độ phức tạp Radon (CC) | 8 |
| CFG | N = 3 nút, E = 1 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (đồ thị có P = 2 thành phần rời: E − N + 2P = 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_U008_SubmissionContent_form_valid.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U008_SubmissionContent_form_valid.py), [`test_U139_CRUDView_get_url_pattern.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U139_CRUDView_get_url_pattern.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
628      @classonlymethod
629      def get_url_pattern(cls, url_base, action):  # noqa: N805 -- classmethod alternative constructor
630          if action == "list":
631              return f"{url_base}/"
632          if action == "create":
633              return f"{url_base}/new/"
634          url_base = f"{url_base}/<{cls.path_converter}:{cls.lookup_field}>"
635          if action == "detail" or (action == "update" and cls.detail_is_update):
636              return f"{url_base}/"
637          if action == "update":
638              return f"{url_base}/edit/"
639          if action == "delete":
640              return f"{url_base}/delete/"
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L630: if action == #quot;list#quot;:"]
  EXIT(["Kết thúc"])
  START --> B1
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: cấu hình coverage của dự án loại trừ các dòng quyết định (`# noqa`, `# pragma: no cover` trong `pyproject.toml`), nên coverage.py không đo.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `action == "list"` (L630) | if | Đúng: U139-WB-01 | Sai: U139-WB-01, U139-WB-02 |
| 2 | `action == "create"` (L632) | if | Đúng: U139-WB-01 | Sai: U139-WB-01, U139-WB-02 |
| 3 | `action == "detail"` (L635) | if | Đúng: U139-WB-01 | Sai: U139-WB-01, U139-WB-02 |
| 4 | `action == "update"` (L635) | if | Đúng: U139-WB-01 | Sai: U139-WB-01, U139-WB-02 |
| 5 | `cls.detail_is_update` (L635) | if | Đúng: U139-WB-01 | Sai: U139-WB-01 |
| 6 | `action == "update"` (L637) | if | Đúng: U139-WB-01 | Sai: U139-WB-01, U139-WB-02 |
| 7 | `action == "delete"` (L639) | if | Đúng: U139-WB-01 | Sai: U139-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U139-WB-01 | Kịch bản dựng trong test: submission content form valid create with scheduling and speaker mail error | assert response.status_code == 302; assert response.url == "/orga/submissions/SUB1/"; assert wip_calls == [(form.instance, {"room": 1})]; … (+2 assert) | action == "list" = Sai; action == "list" = Đúng; action == "create" = Sai; action == "create" = Đúng; action == "detail" = Sai; action == "detail" = Đúng; action == "update" = Sai; action == "update" = Đúng; cls.detail_is_update = Sai; cls.detail_is_update = Đúng; action == "update" = Sai; action == "update" = Đúng; action == "delete" = Đúng | Pass |
| U139-WB-02 | detail_is_update=False; action='unknown' | expected=None ¦ assert CustomCRUD.get_url_pattern("items", action) == expected | action == "list" = Sai; action == "create" = Sai; action == "detail" = Sai; action == "update" = Sai; action == "update" = Sai; action == "delete" = Sai | Pass |

Test tương ứng (pytest node id):

- U139-WB-01: `Unit/bo_test_c2/test_U008_SubmissionContent_form_valid.py::test_submission_content_form_valid_create_with_scheduling_and_speaker_mail_error`
- U139-WB-02: `Unit/bo_test_c2/test_U139_CRUDView_get_url_pattern.py::test_crud_view_get_url_pattern[False-unknown-None]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
