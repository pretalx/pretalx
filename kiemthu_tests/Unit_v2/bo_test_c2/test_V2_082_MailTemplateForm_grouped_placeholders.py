from types import SimpleNamespace

from pretalx.mail.interfaces.forms.template import MailTemplateForm


def _ph(is_visible, required_context, sample="val"):
    return SimpleNamespace(
        is_visible=is_visible,
        required_context=list(required_context),
        render_sample=lambda event: sample,
    )


def test_V2_082_C2_empty_loop_exit():
    # Nhánh L39→L49 (thoát vòng lặp ngay)
    form = SimpleNamespace(
        event="EV",
        get_valid_placeholders=lambda ignore_data=True: {},
    )
    assert dict(MailTemplateForm.grouped_placeholders.func(form)) == {}


def test_V2_082_C2_all_branches_visible_invisible_match_and_else():
    # Phủ toàn bộ nhánh:
    # - L39→L40 (lặp), L39→L49 (thoát vòng lặp)
    # - L40→L41 (Đúng): p_hidden (is_visible=False)
    # - L40→L42 (Sai): p_event, p_other
    # - L43→L44 (lặp), L44→L43 (Sai: bỏ qua slot/submission/user), L44→L45 (Đúng: khớp event và break)
    # - L43→L48 (thoát vòng for-else không khớp → grouped["other"])
    p_hidden = _ph(False, ["slot"], "hidden")
    p_event = _ph(True, ["event"], "<i>e</i>")
    p_other = _ph(True, ["custom"], "o")
    form = SimpleNamespace(
        event="EV",
        get_valid_placeholders=lambda ignore_data=True: {
            "h": p_hidden,
            "e": p_event,
            "o": p_other,
        },
    )
    res = MailTemplateForm.grouped_placeholders.func(form)
    assert dict(res) == {"event": [p_event], "other": [p_other]}
    assert p_event.rendered_sample == "&lt;i&gt;e&lt;/i&gt;"
    assert p_other.rendered_sample == "o"
