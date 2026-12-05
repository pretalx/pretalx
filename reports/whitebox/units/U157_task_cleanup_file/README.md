# U157 · `task_cleanup_file`

**Đã phủ đủ C2: 8/8 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tasks.py`](../../../../src/pretalx/common/tasks.py) dòng 55–88 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 11 nút, E = 13 cạnh |
| V(G) = số quyết định + 1 | 4 + 1 = 5 (đồ thị có P = 2 thành phần rời: E − N + 2P = 6) |
| Nhánh C2 | 8/8 |
| Số test case | 4 |
| File test | [`test_U157_task_cleanup_file.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U157_task_cleanup_file.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
54  @app.task(name="pretalx.cleanup_file")
55  def task_cleanup_file(*, model: str, pk, field: str, path: str):
56      from pretalx.common.models.file import CachedFile  # noqa: PLC0415 -- leaf
57      from pretalx.event.models import Event  # noqa: PLC0415 -- leaf
58      from pretalx.person.models import ProfilePicture, SpeakerInformation, User  # noqa: PLC0415 -- leaf
59      from pretalx.submission.models import Answer, Resource, Submission  # noqa: PLC0415 -- leaf
60  
61      models = {
62          "Answer": Answer,
63          "Cachedfile": CachedFile,
64          "Event": Event,
65          "Profilepicture": ProfilePicture,
66          "Resource": Resource,
67          "Speakerinformation": SpeakerInformation,
68          "Submission": Submission,
69          "User": User,
70      }
71      if model not in models:
72          return
73  
74      with scopes_disabled():
75          # The instance may be deleted, or have switched to a different file.
76          # In both cases we want to delete the actual file.
77          instance = models[model].objects.filter(pk=pk).first()
78          if instance:
79              file = getattr(instance, field, None)
80              if file and file.path == path:
81                  return
82  
83          real_path = Path(path)
84          if real_path.exists():
85              try:
86                  default_storage.delete(path)
87              except OSError:
88                  logger.exception("Deleting file %s failed.", path)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L56: from pretalx.common.models.file import CachedFile # noqa: P…"]
  B2{"L61–71: if model not in models"}
  B3["L72: return"]
  B4{"L74–78: if instance"}
  B5{"L79–80: if file and file.path == path"}
  B6["L81: return"]
  B7{"L83–84: if real_path.exists()"}
  B8["L85–86: try: … default_storage.delete(path)"]
  B9["L87–88: except OSError: … logger.exception(#quot;Deleti…"]
  EXIT(["Kết thúc"])
  START --> B1
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> EXIT
  B4 -- Đúng --> B5
  B4 -- Sai --> B7
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> EXIT
  B7 -- Đúng --> B8
  B7 -- Sai --> EXIT
  B8 --> EXIT
  B9 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L71→L72 (Đúng) | U157-WB-04 |
| 2 | L71→L74 (Sai) | U157-WB-02, U157-WB-03, U157-WB-01 |
| 3 | L78→L79 (Đúng) | U157-WB-03, U157-WB-01 |
| 4 | L78→L83 (Sai) | U157-WB-02 |
| 5 | L80→L81 (Đúng) | U157-WB-03 |
| 6 | L80→L83 (Sai) | U157-WB-01 |
| 7 | L84→L85 (Đúng) | U157-WB-02, U157-WB-01 |
| 8 | L84→thoát hàm (Sai) | U157-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U157-WB-01 | has_instance=True | assert deleted == [str(target)] | L71→L74 (Sai); L78→L79 (Đúng); L80→L83 (Sai); L84→L85 (Đúng) | Pass |
| U157-WB-02 | Kịch bản dựng trong test: skips missing and logs delete error | assert deleted == []; assert f"Deleting file {existing} failed." in caplog.text | L71→L74 (Sai); L78→L83 (Sai); L84→L85 (Đúng); L84→thoát hàm (Sai) | Pass |
| U157-WB-03 | Kịch bản dựng trong test: keeps file still referenced | assert deleted == []; assert target.exists() | L71→L74 (Sai); L78→L79 (Đúng); L80→L81 (Đúng) | Pass |
| U157-WB-04 | Kịch bản dựng trong test: returns for unknown model | Không ném ngoại lệ (test không có assert: chạy hết là đạt) | L71→L72 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U157-WB-01: `Unit/bo_test_c2/test_U157_task_cleanup_file.py::test_task_cleanup_file_deletes_existing_unreferenced_file[True]`
- U157-WB-02: `Unit/bo_test_c2/test_U157_task_cleanup_file.py::test_task_cleanup_file_skips_missing_and_logs_delete_error`
- U157-WB-03: `Unit/bo_test_c2/test_U157_task_cleanup_file.py::test_task_cleanup_file_keeps_file_still_referenced`
- U157-WB-04: `Unit/bo_test_c2/test_U157_task_cleanup_file.py::test_task_cleanup_file_returns_for_unknown_model`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
