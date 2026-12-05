"""V2-082 (MailTemplateForm.grouped_placeholders) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `placeholders` (từ `self.get_valid_placeholders(ignore_data=True)`), `placeholder.required_context`, `placeholder.is_visible`, `placeholder.render_sample(self.event)` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace

from pretalx.mail.interfaces.forms.template import MailTemplateForm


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
