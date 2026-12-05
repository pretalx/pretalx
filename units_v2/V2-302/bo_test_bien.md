# U354 · `deliver_payload` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/domain/smtp.py` (dòng 202–238)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U354_deliver_payload.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U354-BB-05 | Biên | to: 0 | DEBUG=False, backend smtp | to='x@example.com', event=None, subject='S', body='B', html=None | Return None; resolve_envelope/build_message/send_messages không được gọi | Đúng như kết quả mong đợi | Pass |
| U354-BB-06 | Cận biên | to: 1 địa chỉ (ngay trên biên 0); event P1 | mock backend | to='a@pretalx.org', event=None | build_message gọi với to=['a@pretalx.org'], sender từ resolve_envelope(None,...); backend.send_messages([email]) gọi 1 lần | Đúng như kết quả mong đợi | Pass |
