"""V2-082 (MailTemplateForm.grouped_placeholders) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): số lượng placeholder từ get_valid_placeholders(ignore_data=True), số ngữ cảnh bắt buộc (placeholder.required_context)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): placeholder.is_visible, placeholder.render_sample(self.event)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from pretalx.mail.interfaces.forms.template import MailTemplateForm

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _make_placeholder(is_visible=True, required_context=(), sample="sample"):
    called = []

    def render_sample(event):
        called.append(event)
        return sample

    return SimpleNamespace(
        is_visible=is_visible,
        required_context=list(required_context),
        render_sample=render_sample,
        _called=called,
    )

def _make_form(placeholders, event="EV"):
    return SimpleNamespace(
        event=event,
        get_valid_placeholders=lambda ignore_data=True: placeholders,
    )

def test_V2_082_BB_01_empty_placeholders():
    form = _make_form({})
    res = MailTemplateForm.grouped_placeholders.func(form)
    assert dict(res) == {}

def test_V2_082_BB_02_invisible_placeholder_skipped():
    ph = _make_placeholder(is_visible=False, required_context=["event"], sample="X")
    form = _make_form({"p": ph})
    res = MailTemplateForm.grouped_placeholders.func(form)
    assert dict(res) == {}
    assert ph._called == []

def test_V2_082_BB_03_visible_html_escaped_and_grouped():
    ph = _make_placeholder(is_visible=True, required_context=["event"], sample="<b>Conf</b>")
    form = _make_form({"p": ph}, event="EV1")
    res = MailTemplateForm.grouped_placeholders.func(form)
    assert dict(res) == {"event": [ph]}
    assert ph.rendered_sample == "&lt;b&gt;Conf&lt;/b&gt;"
    assert ph._called == ["EV1"]

def test_V2_082_BB_04_multiple_contexts_picks_most_specific():
    ph = _make_placeholder(is_visible=True, required_context=["event", "slot"], sample="S")
    form = _make_form({"p": ph})
    res = MailTemplateForm.grouped_placeholders.func(form)
    assert dict(res) == {"slot": [ph]}

def test_V2_082_BB_05_unknown_context_falls_back_to_other():
    ph = _make_placeholder(is_visible=True, required_context=["unknown"], sample="U")
    form = _make_form({"p": ph})
    res = MailTemplateForm.grouped_placeholders.func(form)
    assert dict(res) == {"other": [ph]}

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _ph(required_context, sample="ok"):
    return SimpleNamespace(
        is_visible=True,
        required_context=list(required_context),
        render_sample=lambda event: sample,
    )

def _form(placeholders):
    return SimpleNamespace(
        event="EV",
        get_valid_placeholders=lambda ignore_data=True: placeholders,
    )

def test_V2_082_BB_06_boundary_zero_placeholders():
    res = MailTemplateForm.grouped_placeholders.func(_form({}))
    assert dict(res) == {}

def test_V2_082_BB_07_near_boundary_one_placeholder():
    p1 = _ph(["user"])
    res = MailTemplateForm.grouped_placeholders.func(_form({"a": p1}))
    assert dict(res) == {"user": [p1]}

def test_V2_082_BB_08_near_boundary_two_placeholders():
    p1 = _ph(["submission"])
    p2 = _ph(["submission"])
    res = MailTemplateForm.grouped_placeholders.func(_form({"a": p1, "b": p2}))
    assert dict(res) == {"submission": [p1, p2]}

def test_V2_082_BB_09_boundary_empty_required_context():
    p1 = _ph([])
    res = MailTemplateForm.grouped_placeholders.func(_form({"a": p1}))
    assert dict(res) == {"other": [p1]}

def test_V2_082_BB_10_near_boundary_single_required_context():
    p1 = _ph(["slot"])
    res = MailTemplateForm.grouped_placeholders.func(_form({"a": p1}))
    assert dict(res) == {"slot": [p1]}

def test_V2_082_BB_11_near_boundary_two_required_contexts():
    p1 = _ph(["event", "submission"])
    res = MailTemplateForm.grouped_placeholders.func(_form({"a": p1}))
    assert dict(res) == {"submission": [p1]}
