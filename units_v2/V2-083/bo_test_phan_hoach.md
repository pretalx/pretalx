# V2-083 · `AddSpeakerForm.clean_speaker` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/forms/submission.py` (dòng 167–185)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_083_AddSpeakerForm_clean_speaker.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.cleaned_data.get("speaker")``, ``self.standalone``, `Kết quả tra cứu `SpeakerProfile` (khi `profile:` và `standalone=False`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.cleaned_data.get("speaker")` | P1: `None` / `""` / chỉ khoảng trắng `"   "` → `None`; P2: Tiền tố `"profile:<code>"` → tra cứu `SpeakerProfile`; P3: Email hợp lệ (vd `"user@example.com"`) → trả về email | P4: Chuỗi không có tiền tố `"profile:"` và không phải email hợp lệ (vd `"not-an-email"`) → `ValidationError` | không có biên số – chỉ phân hoạch |
| `self.standalone` | P1: `False` → cho phép tra cứu `"profile:"`; P2: `True` (khi đầu vào là `"profile:"` → `ValidationError`) | không có | không có biên số – chỉ phân hoạch |
| Kết quả tra cứu `SpeakerProfile` (khi `profile:` và `standalone=False`) | P1: Tìm thấy `profile` → trả về `profile` | P2: Không tìm thấy (`None`) → `ValidationError` | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-083-BB-01 | `speaker`: P1 (`None` / `"   "`) | `cleaned_data={"speaker": "   "}`, `standalone=False` | `AddSpeakerForm.clean_speaker(form)` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-083-BB-02 | `speaker`: P2; `standalone`: P2 (`True`) | `cleaned_data={"speaker": "profile:ABC123"}`, `standalone=True` | `AddSpeakerForm.clean_speaker(form)` | Ném `ValidationError("This speaker already exists.")` | Đúng như kết quả mong đợi | Pass |
| V2-083-BB-03 | `speaker`: P2; `standalone`: P1 (`False`); `profile`: P1 | `cleaned_data={"speaker": "  profile:ABC123  "}`, `standalone=False`, ORM trả về `fake_profile` | `AddSpeakerForm.clean_speaker(form)` | Truy vấn `code__iexact="ABC123"` và trả về `fake_profile` | Đúng như kết quả mong đợi | Pass |
| V2-083-BB-04 | `speaker`: P2; `standalone`: P1 (`False`); `profile`: P2 (`None`) | `cleaned_data={"speaker": "profile:MISSING"}`, `standalone=False`, ORM trả về `None` | `AddSpeakerForm.clean_speaker(form)` | Ném `ValidationError("This speaker profile does not exist (anymore).")` | Đúng như kết quả mong đợi | Pass |
| V2-083-BB-05 | `speaker`: P3 (email hợp lệ) | `cleaned_data={"speaker": "  alice@example.com  "}`, `standalone=True` | `AddSpeakerForm.clean_speaker(form)` | Trả về `"alice@example.com"` | Đúng như kết quả mong đợi | Pass |
| V2-083-BB-06 | `speaker`: P4 (email không hợp lệ) | `cleaned_data={"speaker": "invalid-email"}`, `standalone=False` | `AddSpeakerForm.clean_speaker(form)` | Ném `forms.ValidationError` | Đúng như kết quả mong đợi | Pass |
