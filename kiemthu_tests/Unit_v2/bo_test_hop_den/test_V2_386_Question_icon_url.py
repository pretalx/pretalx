"""V2-386 (Question.icon_url) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.show_icon, self.event.slug, self.pk
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from pretalx.submission.models import question as question_mod

from pretalx.submission.models.question import Question

def test_V2_386_BB_01_show_icon_true_returns_reversed_url(monkeypatch):
    reverse_mock = MagicMock(return_value="/api/events/demo/questions/42/icon/")
    monkeypatch.setattr(question_mod, "reverse", reverse_mock)
    q = SimpleNamespace(show_icon=True, event=SimpleNamespace(slug="demo"), pk=42)

    result = Question.icon_url.func(q)
    assert result == "/api/events/demo/questions/42/icon/"
    reverse_mock.assert_called_once_with(
        "api:question-icon", kwargs={"event": "demo", "pk": 42}
    )

def test_V2_386_BB_02_show_icon_false_returns_none(monkeypatch):
    reverse_mock = MagicMock()
    monkeypatch.setattr(question_mod, "reverse", reverse_mock)
    q = SimpleNamespace(show_icon=False, event=SimpleNamespace(slug="demo"), pk=42)

    assert Question.icon_url.func(q) is None
    reverse_mock.assert_not_called()
