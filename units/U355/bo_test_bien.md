# U355 · `expire_stale_mails_periodic` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/receivers.py` (dòng 15–20)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U355_expire_stale_mails_periodic.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U355-BB-03 | Biên | count 0 | không có mail SENDING cũ hơn 1 giờ | expire_stale_mails_periodic(sender=None) | Không log warning | Đúng như kết quả mong đợi | Pass |
| U355-BB-04 | Biên | count 1 | 1 mail state=SENDING, updated = now - 1 giờ - 1 giây | expire_stale_mails_periodic(sender=None) | logger.warning('Expired %d stale queued mails', 1); mail chuyển DRAFT, error_data type 'TimeoutError' | Đúng như kết quả mong đợi | Pass |
| U355-BB-05 | Cận biên | updated = now - 1 giờ + 1 giây | 1 mail SENDING mới hơn 1 giờ | expire_stale_mails_periodic(sender=None) | Không đổi state; không log | Đúng như kết quả mong đợi | Pass |
| U355-BB-06 | Cận biên | count 2 | 2 mail SENDING cũ hơn 1 giờ | expire_stale_mails_periodic(sender=None) | logger.warning với count=2 | Đúng như kết quả mong đợi | Pass |
