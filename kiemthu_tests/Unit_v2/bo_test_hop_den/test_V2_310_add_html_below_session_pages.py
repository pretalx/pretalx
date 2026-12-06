"""V2-310 (add_html_below_session_pages) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): display_settings['texts']['agenda_session_below']
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from django.test import RequestFactory
from pretalx.common.templatetags.rich_text import rich_text
from pretalx.orga.receivers import add_html_below_session_pages


# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===


@pytest.fixture
def event():
    return SimpleNamespace(name="Demo", display_settings={})


def call_below(event):
    request = RequestFactory().get("/")
    request.event = event
    sub = SimpleNamespace(pk=1, event=event)
    return add_html_below_session_pages(
        sender=event, request=request, submission=sub
    )


def test_V2_310_BB_01(event):
    event.display_settings = {"texts": {"agenda_session_below": "**Hi**"}}
    assert "<strong>Hi</strong>" in call_below(event)


@pytest.mark.parametrize(
    "settings",
    [{}, {"texts": {"agenda_session_below": ""}}],
    ids=["V2-310-BB-02", "V2-310-BB-03"],
)
def test_below_empty(event, settings):
    event.display_settings = settings
    assert call_below(event) == ""


# NGHI LỖI: không xử lý texts=None (AttributeError)
def test_V2_310_BB_04(event):
    event.display_settings = {"texts": None}
    assert call_below(event) == ""


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


@pytest.mark.parametrize("text", ["a", "ab"], ids=["V2-310-BB-05", "V2-310-BB-06"])
def test_below_length(event, text):
    event.display_settings = {"texts": {"agenda_session_below": text}}
    result = call_below(event)
    assert result == rich_text(text)
    assert result != ""


def test_U360_BB_07_boundary_empty_text(event):
    event.display_settings = {"texts": {"agenda_session_below": ""}}
    assert call_below(event) == ""
