# U295 · `SpeakerCreate.form_valid`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/speaker.py`](../../../../src/pretalx/orga/views/speaker.py) dòng 81–91 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 6 nút, E = 6 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 6 − 6 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U295_SpeakerCreate_form_valid.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U295_SpeakerCreate_form_valid.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
81      def form_valid(self, form):
82          if not form.has_speaker_data:
83              return redirect(self.request.event.orga_urls.speakers)
84          try:
85              with transaction.atomic():
86                  speaker = form.create_speaker(user=self.request.user)
87          except SendMailException as exception:
88              form.add_error(None, str(exception))
89              return self.form_invalid(form)
90          messages.success(self.request, _("The speaker has been created."))
91          return redirect(speaker.orga_urls.base)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L82: if not form.has_speaker_data"}
  B2["L83: return redirect(self.request.event.orga_urls.speakers)"]
  B3["L84–91: try: … return redirect(speaker.orga_…"]
  B4["L87–89: except SendMailException as e… … return self.form_invalid(form)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> EXIT
  B4 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L82→L83 (Đúng) | U295-WB-02 |
| 2 | L82→L84 (Sai) | U295-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U295-WB-01 | Kịch bản dựng trong test: speaker create form valid creates speaker and redirects | assert created_with == [view.request.user]; assert len(success_calls) == 1; assert response.status_code == 302; … (+1 assert) | L82→L84 (Sai) | Pass |
| U295-WB-02 | Kịch bản dựng trong test: speaker create form valid without speaker data | assert response.status_code == 302; assert response.url == "/orga/speakers/" | L82→L83 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U295-WB-01: `Unit/bo_test_c2/test_U295_SpeakerCreate_form_valid.py::test_speaker_create_form_valid_creates_speaker_and_redirects`
- U295-WB-02: `Unit/bo_test_c2/test_U295_SpeakerCreate_form_valid.py::test_speaker_create_form_valid_without_speaker_data`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
