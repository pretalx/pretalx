# V2-023 · `AddSpeakerForm.clean` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/forms/submission.py` (dòng 187–215)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_023_AddSpeakerForm_clean.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `data["speaker"]` | P1: `SpeakerProfile` (`is_managed=True`, có `effective_email`); P2: `SpeakerProfile` (`is_managed=False` hoặc không gửi invite); P3: chuỗi email; P4: `None`/rỗng | P5: `SpeakerProfile` (`is_managed=True`, `effective_email` rỗng, khi `send_invite=True`) → lỗi `send_invite` | không có biên số |
| `data["email"]` | P1: có email (hoặc được sao chép từ `speaker`); P2: rỗng | — | không có biên số |
| `data["send_invite"]` | P1: `True`; P2: `False` | — | không có biên số (bool) |
| `data["name"]` & `data["confirm_email_less"]` (khi không có email) | P1: `name` rỗng; P2: có `name` và `confirm_email_less=True` | P3: có `name` và `confirm_email_less=False` → lỗi `confirm_email_less` | không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-023-BB-01 | `speaker`: P5; `send_invite`: P1 | `SpeakerProfile(is_managed=True, effective_email="")` | `{"speaker": spk, "send_invite": True}` | Thêm lỗi ở `"send_invite"`, không gọi `_validate_invite_text`, trả về `data` | Đúng như kết quả mong đợi | Pass |
| V2-023-BB-02 | `speaker`: P1; `send_invite`: P1 | `SpeakerProfile(is_managed=True, effective_email="a@b.com")` | `{"speaker": spk, "send_invite": True}` | Không lỗi, gọi `_validate_invite_text(data)`, trả về `data` | Đúng như kết quả mong đợi | Pass |
| V2-023-BB-03 | `speaker`: P2; `send_invite`: P2 | `SpeakerProfile(is_managed=False, effective_email="")` | `{"speaker": spk, "send_invite": False}` | Không lỗi, không gọi `_validate_invite_text`, trả về `data` | Đúng như kết quả mong đợi | Pass |
| V2-023-BB-04 | `speaker`: P3; `send_invite`: P1 | — | `{"speaker": "new@b.com", "send_invite": True}` | `data["email"] == "new@b.com"`, gọi `_validate_invite_text(data)`, không lỗi | Đúng như kết quả mong đợi | Pass |
| V2-023-BB-05 | `speaker`: P4; `email`: P1; `send_invite`: P2 | — | `{"speaker": None, "email": "e@b.com", "send_invite": False}` | Không lỗi, không gọi `_validate_invite_text`, trả về `data` | Đúng như kết quả mong đợi | Pass |
| V2-023-BB-06 | `speaker`: P4; `email`: P2; `name & confirm`: P3 | — | `{"speaker": None, "email": "", "name": "Alice", "confirm_email_less": False}` | Thêm lỗi ở `"confirm_email_less"`, trả về `data` | Đúng như kết quả mong đợi | Pass |
| V2-023-BB-07 | `speaker`: P4; `email`: P2; `name & confirm`: P2 | — | `{"speaker": None, "email": "", "name": "Alice", "confirm_email_less": True}` | Không lỗi, trả về `data` | Đúng như kết quả mong đợi | Pass |
