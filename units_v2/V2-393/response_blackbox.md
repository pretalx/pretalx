# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-393` (`Submission.display_title_with_speakers`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/models/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_393_Submission_display_title_with_speakers.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.sorted_speakers | P1: rỗng ([], không có diễn giả); P2: không rỗng (có >= 1 diễn giả) | — |
| Self.title | P1: tiêu đề không rỗng (vd. "Intro to Python"); P2: tiêu đề rỗng "" | — |
| Self.display_speaker_names | P1: tên diễn giả (vd. "Alice, Bob") | — |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-393-BB-01` | Phân hoạch | sorted_speakers: P1; title: P1 | phrases.base mặc định | title="Intro to Python", sorted_speakers=[], display_speaker_names="" | Tiêu đề bọc ngoặc kép mở/đóng, không có hậu tố "by ..." | Đúng như kết quả mong đợi | **Pass** |
| `V2-393-BB-02` | Phân hoạch | sorted_speakers: P2; title: P1; display_speaker_names: P1 | phrases.base mặc định, ngôn ngữ "en" | title="Intro to Python", sorted_speakers=[speaker1], display_speaker_names="Alice, Bob" | "{quotation_open}Intro to Python{quotation_close} by Alice, Bob" | Đúng như kết quả mong đợi | **Pass** |
| `V2-393-BB-03` | Phân hoạch | sorted_speakers: P1; title: P2 | phrases.base mặc định | title="", sorted_speakers=[], display_speaker_names="" | "{quotation_open}{quotation_close}" | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_393_Submission_display_title_with_speakers.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_393_Submission_display_title_with_speakers.py
"""V2-393 (Submission.display_title_with_speakers) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.sorted_speakers, self.title, self.display_speaker_names
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from django.utils import translation

from pretalx.common.text.phrases import phrases

from pretalx.submission.models.submission import Submission

def test_V2_393_BB_01_without_speakers():
    with translation.override("en"):
        sub = SimpleNamespace(
            title="Intro to Python",
            sorted_speakers=[],
            display_speaker_names="",
        )
        expected = f"{phrases.base.quotation_open}Intro to Python{phrases.base.quotation_close}"
        assert Submission.display_title_with_speakers.func(sub) == expected

def test_V2_393_BB_02_with_speakers():
    with translation.override("en"):
        sub = SimpleNamespace(
            title="Intro to Python",
            sorted_speakers=[SimpleNamespace(name="Alice")],
            display_speaker_names="Alice, Bob",
        )
        quoted = f"{phrases.base.quotation_open}Intro to Python{phrases.base.quotation_close}"
        assert Submission.display_title_with_speakers.func(sub) == f"{quoted} by Alice, Bob"

def test_V2_393_BB_03_empty_title_without_speakers():
    with translation.override("en"):
        sub = SimpleNamespace(
            title="",
            sorted_speakers=[],
            display_speaker_names="",
        )
        expected = f"{phrases.base.quotation_open}{phrases.base.quotation_close}"
        assert Submission.display_title_with_speakers.func(sub) == expected
```
