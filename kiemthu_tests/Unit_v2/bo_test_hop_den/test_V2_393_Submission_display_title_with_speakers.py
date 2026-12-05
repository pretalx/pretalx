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
