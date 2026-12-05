# U306 · `SubmitterAccessCodeForm.__init__`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/interfaces/forms/access_code.py`](../../../../src/pretalx/submission/interfaces/forms/access_code.py) dòng 17–30 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 7 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 8 − 7 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 2 |
| File test | [`test_U306_SubmitterAccessCodeForm___init.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U306_SubmitterAccessCodeForm___init.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
17      def __init__(self, *args, event, **kwargs):
18          self.event = event
19          initial = kwargs.get("initial", {})
20          if not kwargs.get("instance"):
21              initial["code"] = SubmitterAccessCode.generate_code()
22          kwargs["initial"] = initial
23          super().__init__(*args, **kwargs)
24          self.fields["submission_types"].queryset = SubmissionType.objects.filter(
25              event=self.event
26          )
27          if event.has_active_tracks:
28              self.fields["tracks"].queryset = Track.objects.filter(event=self.event)
29          else:
30              self.fields.pop("tracks")
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L18–20: if not kwargs.get('instance')"}
  B2["L21: initial[#quot;code#quot;] = SubmitterAccessCode.generate_code()"]
  B3{"L22–27: if event.has_active_tracks"}
  B4["L28: self.fields[#quot;tracks#quot;].queryset = Track.objects.filter(event…"]
  B5["L30: self.fields.pop(#quot;tracks#quot;)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L20→L21 (Đúng) | U306-WB-02 |
| 2 | L20→L22 (Sai) | U306-WB-01 |
| 3 | L27→L28 (Đúng) | U306-WB-02 |
| 4 | L27→L30 (Sai) | U306-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U306-WB-01 | Kịch bản dựng trong test: submitter access code form init with instance preserves initial | assert form.initial["code"] == "KEEP"; assert "tracks" not in form.fields | L20→L22 (Sai); L27→L30 (Sai) | Pass |
| U306-WB-02 | has_active_tracks=True | assert form.event is event; assert form.initial["code"] == "GEN123"; assert ("tracks" in form.fields) is has_active_tracks; … (+1 assert) | L20→L21 (Đúng); L27→L28 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U306-WB-01: `Unit/bo_test_c2/test_U306_SubmitterAccessCodeForm___init.py::test_submitter_access_code_form_init_with_instance_preserves_initial`
- U306-WB-02: `Unit/bo_test_c2/test_U306_SubmitterAccessCodeForm___init.py::test_submitter_access_code_form_init_without_instance_generates_code[True]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
