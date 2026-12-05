# U298 · `set_verification_state`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/person/domain/verification.py`](../../../../src/pretalx/person/domain/verification.py) dòng 304–321 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 7 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 8 − 7 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 3 |
| File test | [`test_person_domain_verification_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_person_domain_verification_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
304  def set_verification_state(user, state, *, actor):
305      if state not in (
306          EmailVerificationState.VERIFIED,
307          EmailVerificationState.UNVERIFIED,
308      ):
309          raise ValueError(
310              "Administrators may only set accounts to verified or unverified"
311          )
312      if user.email_verification_state == state:
313          return
314      user.email_verification_state = state
315      user.save(update_fields=["email_verification_state"])
316      user.log_action(
317          "pretalx.user.email.verification.set",
318          person=actor,
319          orga=True,
320          data={"state": state},
321      )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L305: if state not in (EmailVerificationState.VERIFIED, EmailVeri…"}
  B2["L309: raise ValueError("]
  B3{"L312: if user.email_verification_state == state"}
  B4["L313: return"]
  B5["L314–316: user.email_verification_state… … user.log_action("]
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
| 1 | L305→L309 (Đúng) | U298-WB-02 |
| 2 | L305→L312 (Sai) | U298-WB-03, U298-WB-01 |
| 3 | L312→L313 (Đúng) | U298-WB-01 |
| 4 | L312→L314 (Sai) | U298-WB-03 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U298-WB-01 | Kịch bản dựng trong test: returns early when unchanged | assert result is None; assert calls["saved"] == []; assert calls["logged"] == [] | L305→L312 (Sai); L312→L313 (Đúng) | Pass |
| U298-WB-02 | Kịch bản dựng trong test: rejects invalid state | assert calls["saved"] == []; assert calls["logged"] == []; ném ValueError | L305→L309 (Đúng) | Pass |
| U298-WB-03 | initial_state=EmailVerificationState.UNVERIFIED; target_state=EmailVerificationState.VERIFIED | assert user.email_verification_state == target_state; assert calls["saved"] == [{"update_fields": ["email_verification_state"]}]; assert calls["logged"] == [ ( "pretalx.user.email.verification.set", {"person": actor, "orga": True, "data": {"state": target_state}}, ) ] | L305→L312 (Sai); L312→L314 (Sai) | Pass |

Test tương ứng (pytest node id):

- U298-WB-01: `Unit/whitebox/test_person_domain_verification_units.py::test_set_verification_state_returns_early_when_unchanged`
- U298-WB-02: `Unit/whitebox/test_person_domain_verification_units.py::test_set_verification_state_rejects_invalid_state`
- U298-WB-03: `Unit/whitebox/test_person_domain_verification_units.py::test_set_verification_state_updates_and_logs[unverified-verified]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
