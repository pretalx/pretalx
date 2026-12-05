# U355 · `expire_stale_mails_periodic`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/mail/receivers.py`](../../../../src/pretalx/mail/receivers.py) dòng 15–20 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 4 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (đồ thị có P = 2 thành phần rời: E − N + 2P = 3) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U355_expire_stale_mails_periodic.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U355_expire_stale_mails_periodic.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
13  @receiver(signal=periodic_task)
14  @minimum_interval(minutes_after_success=15)
15  def expire_stale_mails_periodic(sender, **kwargs):
16      from pretalx.mail.domain.queue import expire_stale_queued_mails  # noqa: PLC0415 -- receiver
17  
18      count = expire_stale_queued_mails()
19      if count:
20          logger.warning("Expired %d stale queued mails", count)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L16: from pretalx.mail.domain.queue import expire_stale_queued_m…"]
  B2{"L18–19: if count"}
  B3["L20: logger.warning(#quot;Expired %d stale queued mails#quot;, count)"]
  EXIT(["Kết thúc"])
  START --> B1
  B2 -- Đúng --> B3
  B2 -- Sai --> EXIT
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L19→L20 (Đúng) | U355-WB-02 |
| 2 | L19→thoát hàm (Sai) | U355-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U355-WB-01 | expired_count=0 | assert warnings == [("Expired %d stale queued mails", expired_count)]; assert warnings == [] | L19→thoát hàm (Sai) | Pass |
| U355-WB-02 | expired_count=3 | assert warnings == [("Expired %d stale queued mails", expired_count)]; assert warnings == [] | L19→L20 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U355-WB-01: `Unit/bo_test_c2/test_U355_expire_stale_mails_periodic.py::test_expire_stale_mails_periodic_logs_only_when_nonzero[0]`
- U355-WB-02: `Unit/bo_test_c2/test_U355_expire_stale_mails_periodic.py::test_expire_stale_mails_periodic_logs_only_when_nonzero[3]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
