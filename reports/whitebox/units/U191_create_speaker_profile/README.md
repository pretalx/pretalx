# U191 · `create_speaker_profile`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/person/domain/profile.py`](../../../../src/pretalx/person/domain/profile.py) dòng 21–41 |
| Độ phức tạp Radon (CC) | 6 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U191_create_speaker_profile.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U191_create_speaker_profile.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
21  def create_speaker_profile(event, *, name=None, email=None, locale=None, log_user=None):
22      """Create a managed, organiser-created speaker profile.
23  
24      Invitation sending must be handled separately."""
25      if not email and not name:
26          raise ValueError("create_speaker_profile() requires an email or a name")
27      profile = SpeakerProfile(
28          event=event,
29          name=name or None,
30          email=email or None,
31          locale=locale or None,
32          origin=SpeakerProfileOrigin.ORGA,
33      )
34      profile.save()
35      profile.log_action(
36          "pretalx.speaker.create",
37          person=log_user,
38          orga=True,
39          data={"email": profile.effective_email, "name": profile.get_display_name()},
40      )
41      return profile
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L25: if not email and (not name)"}
  B2["L26: raise ValueError(#quot;create_speaker_profile() requires an emai…"]
  B3["L27–41: profile = SpeakerProfile( … return profile"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L25→L26 (Đúng) | U191-WB-01 |
| 2 | L25→L27 (Sai) | U191-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U191-WB-01 | Kịch bản dựng trong test: requires email or name | ném ValueError | L25→L26 (Đúng) | Pass |
| U191-WB-02 | Kịch bản dựng trong test: saves and logs | assert result is created[0]; assert result.saved is True; assert result.kwargs == { "event": event, "name": "Ada Lovelace", "email": "ada@example.com", "locale": "en", "origin": SpeakerProfileOrigin.ORGA, }; … (+1 assert) | L25→L27 (Sai) | Pass |

Test tương ứng (pytest node id):

- U191-WB-01: `Unit/bo_test_c2/test_U191_create_speaker_profile.py::test_create_speaker_profile_requires_email_or_name`
- U191-WB-02: `Unit/bo_test_c2/test_U191_create_speaker_profile.py::test_create_speaker_profile_saves_and_logs`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
