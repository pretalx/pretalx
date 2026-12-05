# U359 · `AddSpeakerForm._render_invite`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/forms/submission.py`](../../../../src/pretalx/orga/forms/submission.py) dòng 135–154 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U359_AddSpeakerForm__render_invite.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U359_AddSpeakerForm__render_invite.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
135      def _render_invite(self, locale):
136          context_kwargs = {"event": self.event}
137          if self.submission:
138              context_kwargs["submission"] = self.submission
139          with override(locale):
140              context = get_mail_context(**context_kwargs)
141              return {
142                  "subject": str(
143                      format_map(
144                          str(self.invite_template.subject),
145                          context,
146                          raise_on_missing=False,
147                      )
148                  ),
149                  "text": str(
150                      format_map(
151                          str(self.invite_template.text), context, raise_on_missing=False
152                      )
153                  ),
154              }
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L136–137: if self.submission"}
  B2["L138: context_kwargs[#quot;submission#quot;] = self.submission"]
  B3["L139–141: with override(locale): … return {"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L137→L138 (Đúng) | U359-WB-02 |
| 2 | L137→L139 (Sai) | U359-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U359-WB-01 | with_submission=False | assert rendered == {"subject": "Hi Ada", "text": "Body Ada"}; assert ("submission" in captured["kwargs"]) is with_submission | L137→L139 (Sai) | Pass |
| U359-WB-02 | with_submission=True | assert rendered == {"subject": "Hi Ada", "text": "Body Ada"}; assert ("submission" in captured["kwargs"]) is with_submission | L137→L138 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U359-WB-01: `Unit/bo_test_c2/test_U359_AddSpeakerForm__render_invite.py::test_add_speaker_form_render_invite_passes_optional_submission[False]`
- U359-WB-02: `Unit/bo_test_c2/test_U359_AddSpeakerForm__render_invite.py::test_add_speaker_form_render_invite_passes_optional_submission[True]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
