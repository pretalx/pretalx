# U263 · `ProfileView.profile_form`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 4/4 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/cfp/views/user.py`](../../../../src/pretalx/cfp/views/user.py) dòng 103–115 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_U263_ProfileView_profile_form.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U263_ProfileView_profile_form.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
101      @context
102      @cached_property
103      def profile_form(self):
104          bind = is_form_bound(self.request, "profile")
105          return SpeakerProfileForm(
106              instance=self.request.user.get_speaker(self.request.event),
107              event=self.request.event,
108              read_only=not self.can_edit_speaker,
109              with_email=False,
110              field_configuration=self.request.event.cfp_flow.get_step_config(
111                  "profile"
112              ).get("fields"),
113              data=self.request.POST if bind else None,
114              files=self.request.FILES if bind else None,
115          )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L104–105: bind = is_form_bound(self.req… … return SpeakerProfileForm("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `bind` (L113) | biểu thức ba ngôi | Đúng: U263-WB-02 | Sai: U263-WB-01 |
| 2 | `bind` (L114) | biểu thức ba ngôi | Đúng: U263-WB-02 | Sai: U263-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U263-WB-01 | bound=False; can_edit=False | assert result == "profile-form"; assert captured["instance"] is speaker; assert captured["event"] is event; … (+7 assert) | bind = Sai; bind = Sai | Pass |
| U263-WB-02 | bound=True; can_edit=True | assert result == "profile-form"; assert captured["instance"] is speaker; assert captured["event"] is event; … (+7 assert) | bind = Đúng; bind = Đúng | Pass |

Test tương ứng (pytest node id):

- U263-WB-01: `Unit/bo_test_c2/test_U263_ProfileView_profile_form.py::test_profile_view_profile_form_passes_expected_kwargs[False-False]`
- U263-WB-02: `Unit/bo_test_c2/test_U263_ProfileView_profile_form.py::test_profile_view_profile_form_passes_expected_kwargs[True-True]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
