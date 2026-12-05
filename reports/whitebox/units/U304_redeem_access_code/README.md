# U304 · `redeem_access_code`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/domain/access_code.py`](../../../../src/pretalx/submission/domain/access_code.py) dòng 24–36 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_submission_domain_access_code_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_domain_access_code_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
23  @transaction.atomic
24  def redeem_access_code(access_code):
25      # Lock so that concurrent redemptions don't exceed ``maximum_uses``
26      locked = (
27          SubmitterAccessCode.objects.select_for_update()
28          .filter(pk=access_code.pk)
29          .first()
30      )
31      if locked is None or not locked.redemptions_valid:
32          raise SubmissionError(_("This access code can no longer be used."))
33      SubmitterAccessCode.objects.filter(pk=access_code.pk).update(
34          redeemed=F("redeemed") + 1
35      )
36      access_code.refresh_from_db(fields=["redeemed"])
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L26–31: if locked is None or not locked.redemptions_valid"}
  B2["L32: raise SubmissionError(_(#quot;This access code can no longer be …"]
  B3["L33–36: SubmitterAccessCode.objects.f… … access_code.refresh_from_db(f…"]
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
| 1 | L31→L32 (Đúng) | U304-WB-02 |
| 2 | L31→L33 (Sai) | U304-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U304-WB-01 | Kịch bản dựng trong test: increments and refreshes when valid | assert calls["filter_kwargs"] == {"pk": 7}; assert "redeemed" in calls["update_kwargs"]; assert refreshed == [{"fields": ["redeemed"]}] | L31→L33 (Sai) | Pass |
| U304-WB-02 | Kịch bản dựng trong test: raises when locked missing | ném SubmissionError | L31→L32 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U304-WB-01: `Unit/whitebox/test_submission_domain_access_code_units.py::test_redeem_access_code_increments_and_refreshes_when_valid`
- U304-WB-02: `Unit/whitebox/test_submission_domain_access_code_units.py::test_redeem_access_code_raises_when_locked_missing`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
