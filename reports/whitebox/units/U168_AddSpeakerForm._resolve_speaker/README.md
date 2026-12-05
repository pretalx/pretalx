# U168 · `AddSpeakerForm._resolve_speaker`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/forms/submission.py`](../../../../src/pretalx/orga/forms/submission.py) dòng 241–257 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 7 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 8 − 7 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 3 |
| File test | [`test_U168_AddSpeakerForm__resolve_speaker.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U168_AddSpeakerForm__resolve_speaker.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
241      def _resolve_speaker(self, user):
242          data = self.cleaned_data
243          speaker = data.get("speaker")
244          if isinstance(speaker, SpeakerProfile):
245              return speaker
246          if (email := data.get("email")) and (
247              existing := speaker_by_email(self.event, email)
248          ):
249              return existing
250          self.created_profile = True
251          return create_speaker_profile(
252              self.event,
253              name=data.get("name") or None,
254              email=data.get("email") or None,
255              locale=data.get("locale") or None,
256              log_user=user,
257          )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L242–244: if isinstance(speaker, SpeakerProfile)"}
  B2["L245: return speaker"]
  B3{"L246: if (email := data.get('email')) and (existing := speaker_by…"}
  B4["L249: return existing"]
  B5["L250–251: self.created_profile = True … return create_speaker_profile("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L244→L245 (Đúng) | U168-WB-03 |
| 2 | L244→L246 (Sai) | U168-WB-02, U168-WB-01 |
| 3 | L246→L249 (Đúng) | U168-WB-02 |
| 4 | L246→L250 (Sai) | U168-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U168-WB-01 | Kịch bản dựng trong test: add speaker form resolve speaker creates new profile | assert result is created; assert form.created_profile is True; assert captured["event"] is form.event; … (+1 assert) | L244→L246 (Sai); L246→L250 (Sai) | Pass |
| U168-WB-02 | Kịch bản dựng trong test: add speaker form resolve speaker returns existing by email | assert form._resolve_speaker(user=None) is existing | L244→L246 (Sai); L246→L249 (Đúng) | Pass |
| U168-WB-03 | Kịch bản dựng trong test: add speaker form resolve speaker returns selected profile | assert form._resolve_speaker(user=None) is profile | L244→L245 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U168-WB-01: `Unit/bo_test_c2/test_U168_AddSpeakerForm__resolve_speaker.py::test_add_speaker_form_resolve_speaker_creates_new_profile`
- U168-WB-02: `Unit/bo_test_c2/test_U168_AddSpeakerForm__resolve_speaker.py::test_add_speaker_form_resolve_speaker_returns_existing_by_email`
- U168-WB-03: `Unit/bo_test_c2/test_U168_AddSpeakerForm__resolve_speaker.py::test_add_speaker_form_resolve_speaker_returns_selected_profile`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
